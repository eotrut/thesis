/* ==========================================================================
   AURA — Shared Navbar + Backend API helper  (DESKTOP APP COPY)
   Forked from website/nav.js for the desktop app (desktop/aura_desktop.py).
   Differences: a side menu with the three tools, Licenses in the footer,
   and error text that talks about the app instead of `python backend/app.py`. In the app the
   pages are always served by the backend itself, so the API is same-origin.
   Renders the side menu into <div id="navbar"></div> and highlights
   the current page based on <body data-page="...">.
   Also exposes window.AURA.api* helpers used by the dashboard, camera view,
   and color-recommendation pages to talk to the Python backend.
   ========================================================================== */

(function () {
  /* ---------------------------------------------------------------------- */
  /* Backend API base                                                        */
  /*                                                                         */
  /* Pages can be opened three ways:                                         */
  /*   1. served by the Flask backend  -> http://localhost:5000/index.html   */
  /*      (same origin, so a relative path works)                            */
  /*   2. straight off disk            -> file:///.../website/index.html     */
  /*      (needs the absolute backend URL; the backend sends CORS headers)    */
  /*   3. served by a SEPARATE static server, e.g. `python -m http.server`   */
  /*      on :8000 — same origin has no /api routes, so the relative path    */
  /*      404s and every call fails. This case cannot be detected from the   */
  /*      URL alone, so verifyApiBase() probes /api/status once at startup    */
  /*      and falls back to the default backend port if the probe fails.      */
  /*                                                                         */
  /* Override the port with ?api=http://localhost:5050 — it is remembered in  */
  /* localStorage so you only need to pass it once.                          */
  /* ---------------------------------------------------------------------- */

  var DEFAULT_API_BASE = "http://localhost:5000";

  function resolveApiBase() {
    // Desktop app: the pages are always served by the app's own backend, so
    // the API is same-origin by construction. Never retarget to
    // DEFAULT_API_BASE — that would be a separately running website backend
    // (or nothing), not this app. ?api= and the stored override are ignored.
    if (window.location.protocol === "http:" || window.location.protocol === "https:") {
      return { base: "", explicit: true };
    }

    var override = null;
    try {
      var params = new URLSearchParams(window.location.search);
      if (params.get("api")) {
        override = params.get("api").replace(/\/$/, "");
        localStorage.setItem("aura.apiBase", override);
      } else {
        override = localStorage.getItem("aura.apiBase");
      }
    } catch (e) {
      /* private mode / no storage — fall through to defaults */
    }

    if (override) return { base: override, explicit: true };
    if (window.location.protocol === "file:") return { base: DEFAULT_API_BASE, explicit: true };
    return { base: "", explicit: false }; // assume same origin, but verify below
  }

  var resolved = resolveApiBase();
  var API_BASE = resolved.base;

  function apiUrl(path) {
    if (path.charAt(0) !== "/") path = "/" + path;
    return API_BASE + path;
  }

  /* Probe the assumed base once. If a same-origin guess turns out to have no
     API behind it (static file server), retarget to the default backend port
     before any real request goes out. Resolves to the base that worked, or the
     original guess if nothing responded — callers still get a clear error. */
  function verifyApiBase() {
    if (resolved.explicit) return Promise.resolve(API_BASE);

    function probe(base) {
      return fetch(base + "/api/status", { method: "GET" })
        .then(function (r) { return r.ok ? base : Promise.reject(new Error("not ok")); });
    }

    return probe(API_BASE)
      .catch(function () {
        // Same origin has no API. Try the conventional backend port instead,
        // unless that is where we already are.
        if (window.location.origin === DEFAULT_API_BASE) throw new Error("no api");
        return probe(DEFAULT_API_BASE).then(function (base) {
          API_BASE = base;
          window.AURA.apiBase = base;
          console.info(
            "[AURA] No API on " + window.location.origin +
            " — using the backend at " + base + " instead."
          );
          return base;
        });
      })
      .catch(function () {
        return API_BASE; // nothing reachable; let the real call report it
      });
  }

  var ready = null;
  function whenReady() {
    if (!ready) ready = verifyApiBase();
    return ready;
  }

  /** fetch() against the backend, with a timeout and JSON parsing. */
  function apiFetch(path, options) {
    options = options || {};
    var timeoutMs = options.timeoutMs || 30000;
    var controller = new AbortController();
    var timer = setTimeout(function () {
      controller.abort();
    }, timeoutMs);

    // Wait for the base-URL probe so the very first call already points at a
    // backend that exists, rather than failing once and self-correcting after.
    return whenReady()
      .then(function () {
        return fetch(apiUrl(path), {
          method: options.method || "GET",
          body: options.body,
          signal: controller.signal
        });
      })
      .then(function (response) {
        clearTimeout(timer);
        return response.json().then(
          function (data) {
            if (!response.ok && !data.error) {
              data.error = "Backend returned HTTP " + response.status;
            }
            data.httpStatus = response.status;
            return data;
          },
          function () {
            throw new Error("Backend returned a non-JSON response (HTTP " + response.status + ")");
          }
        );
      })
      .catch(function (err) {
        clearTimeout(timer);
        if (err.name === "AbortError") {
          throw new Error("Request timed out after " + Math.round(timeoutMs / 1000) + "s.");
        }
        if (err instanceof TypeError) {
          // Network-level failure: server down, wrong port, or blocked by CORS.
          throw new Error(
            "Cannot reach the AURA backend at " + (API_BASE || window.location.origin) +
            ". Close AURA and open it again. If it keeps happening, the log is " +
            "%LOCALAPPDATA%\\AURA\\logs\\aura-desktop.log"
          );
        }
        throw err;
      });
  }

  /** Turn a base64 JPEG payload from the API into an <img>-ready data URI. */
  function toDataUri(base64, format) {
    if (!base64) return "";
    if (base64.indexOf("data:") === 0) return base64;
    return "data:image/" + (format || "jpeg") + ";base64," + base64;
  }

  var pages = [
    // Home, Results and About are not part of the app (panel, Oct 2026).
    { href: "dashboard.html", label: "Dashboard", id: "dashboard", icon: "home" },
    { href: "color-recommendation.html", label: "Color Recommendation", id: "color-recommendation", icon: "drop" },
    {
      href: "camera-view.html", label: "Camera View", id: "camera-view", icon: "camera",
      // Tabs of the page, opened as camera-view.html#<tab>. The first is the default.
      tabs: [["live", "Live Feed"], ["upload", "Upload / Playback"], ["toolpath", "Toolpath"]]
    }
  ];
  var licenses = { href: "licenses.html", label: "Licenses", id: "licenses" };

  function icon(name) {
    return '<svg class="icon" aria-hidden="true"><use href="assets/icons.svg#' + name + '"></use></svg>';
  }

  function navLink(href, content, className, isCurrent) {
    return '<a href="' + href + '" class="' + className + (isCurrent ? " active" : "") + '"' +
      (isCurrent ? ' aria-current="page"' : "") + ">" + content + "</a>";
  }

  function renderNavbar() {
    var mount = document.getElementById("navbar");
    if (!mount) return;

    var currentPage = document.body.getAttribute("data-page") || "";

    var linksHtml = pages
      .map(function (page) {
        var isCurrent = page.id === currentPage;
        var tabs = page.tabs || [];
        var openTab = window.location.hash.slice(1) || (tabs[0] && tabs[0][0]);
        var href = page.href + (tabs.length ? "#" + tabs[0][0] : "");
        return navLink(href, icon(page.icon) + page.label, "", isCurrent && !tabs.length) +
          tabs.map(function (tab) {
            return navLink(
              page.href + "#" + tab[0], tab[1], "navbar-sub", isCurrent && openTab === tab[0]
            );
          }).join("");
      })
      .join("");

    mount.innerHTML =
      '<nav class="navbar" aria-label="Main">' +
      '<a href="dashboard.html" class="navbar-logo">AURA</a>' +
      '<button class="navbar-toggle" id="navbar-toggle" type="button" aria-expanded="false" ' +
      'aria-controls="navbar-links">Menu</button>' +
      '<div class="navbar-links" id="navbar-links">' + linksHtml + "</div>" +
      "</nav>";

    var toggle = document.getElementById("navbar-toggle");
    var links = document.getElementById("navbar-links");
    toggle.addEventListener("click", function () {
      toggle.setAttribute("aria-expanded", String(links.classList.toggle("is-open")));
    });
  }

  function renderFooter() {
    var mount = document.getElementById("footer");
    if (!mount) return;
    mount.innerHTML =
      '<footer class="site-footer"><span>AURA &middot; Holy Angel University</span>' +
      navLink(
        licenses.href, licenses.label, "", document.body.getAttribute("data-page") === licenses.id
      ) +
      "</footer>";
  }

  function showToast(message) {
    var existing = document.querySelector(".toast");
    if (existing) existing.remove();

    var toast = document.createElement("div");
    toast.className = "toast";
    toast.textContent = message;
    document.body.appendChild(toast);

    requestAnimationFrame(function () {
      toast.classList.add("is-visible");
    });

    setTimeout(function () {
      toast.classList.remove("is-visible");
      setTimeout(function () {
        toast.remove();
      }, 250);
    }, 2600);
  }

  window.AURA = window.AURA || {};
  window.AURA.showToast = showToast;
  window.AURA.icon = icon;
  window.AURA.apiBase = API_BASE;
  window.AURA.apiUrl = apiUrl;
  window.AURA.apiFetch = apiFetch;
  window.AURA.toDataUri = toDataUri;
  /* Resolves once the API base has been verified. apiFetch() awaits this
     internally; anything that builds a URL by hand (the MJPEG <img> src) must
     await it explicitly, or it will bake in an unverified base. */
  window.AURA.ready = whenReady;

  document.addEventListener("DOMContentLoaded", function () {
    renderNavbar();
    renderFooter();
  });
  // Moves the highlight between tabs, keeping keyboard focus in the menu.
  window.addEventListener("hashchange", function () {
    var hadFocus = !!document.activeElement.closest("#navbar");
    renderNavbar();
    var active = document.querySelector("#navbar a.active");
    if (hadFocus && active) active.focus();
  });
})();
