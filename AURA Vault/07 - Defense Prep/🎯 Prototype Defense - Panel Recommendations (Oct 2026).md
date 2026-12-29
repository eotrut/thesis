---
tags: [defense, panel, recommendations, action-items, prototype-defense]
created: 2026-10-04
status: confirmed by Kurt 2026-10-14 (after listening to the voice message)
---
# 🎯 Prototype Defense — Panel Recommendations (Oct 2026)

> [!info] Related
> [[🧭 Prototype Defense Readiness]] · [[🎯 Post-Defense Recommendations & Action Items]] (the earlier proposal-defense list) · [[🎨 Color Recommendation Module]] · [[🔌 Backend API & Web Integration]] · [[📋 Master Task Tracker]]

> [!success] Confirmed — 2026-10-14
> Written 2026-10-04 from what Kurt remembered of the defense. After listening to the recorded voice message, Kurt confirmed everything here is right; no corrections. Items marked **(my reading)** were interpretations; Kurt confirmed the note as a whole, so treat them as accepted unless he says otherwise.

## Outcome
Defense went well. **Hardware: panel wants nothing changed.** Changes are software-only.

## Software changes asked for

### 1. Remove the non-functional pages
Delete **Home** (`index.html`), **About** (`about.html`) and **Results** (`results.html`) and the matching entries in `website/nav.js`. Panel wants "just the features."
- **Kept:** Color Recommendation, Camera View.
- **Dashboard (`dashboard.html`) stays** — Kurt confirmed 2026-10-04.
- If the app becomes desktop software (item 2), the landing/navbar structure goes away anyway.

### 2. Website → desktop software
Panel suggested moving the whole thing off the browser into an installable/desktop application, "if we can get it to be a software instead."
- **Confirmed by Kurt 2026-10-04: required, not optional.**
- **Website stays in the repo** (Kurt's call, 2026-10-04). The desktop software is a new deliverable alongside it. **(my reading)** the page removals in item 1 apply to the software; whether the website folder itself also loses Home/About/Results is not decided.
- Current stack for reference: Flask backend (`backend/app.py`) serving static HTML/JS pages, opened in a browser.
- Approach options are for the brainstorm, not decided.

### 3. Color Recommendation — demographic-based recommendation with templates
Today: camera view scans the wall and recommends a palette from the image (plus the optional reference image and the 7-category "for whom" dropdown built 2026-08-08, which only *biases* the maths — see [[🎨 Color Recommendation Module]] § Reference Image + Demographic Category).
New ask: a recommendation driven by **demographic**, with **templates** so the user can see **what is popular for that demographic**.
- **(my reading)** this means preset palette/room templates per demographic group (e.g. child, teen, adult man/woman, elderly), browsable, in addition to the camera-scan result — not necessarily replacing it. Not yet confirmed.
- Existing building blocks: 7 categories already in `CATEGORY_BIAS`, and the demographic literature in [[📚 Literature Review Master]] Theme 7 (10 papers).
- **Caveat to carry into the brainstorm:** "popular" needs a source. The 10 papers give colour-*preference tendencies* by age/gender, not popularity rankings or sales data. Templates should be labelled by what the literature supports, not invented popularity numbers.

### 4. General UI improvements
Fonts and overall look judged weak. To be done as part of the software migration rather than polishing the website first.

### 5. Credit the licenses used
If the project becomes distributed software, the licenses of what it bundles must be credited (an Acknowledgements / Licenses screen + a `LICENSES`/`NOTICE` file).
- **(my reading) things to inventory:** Ultralytics YOLOv8 (the package is AGPL-3.0 as far as I know — the one that matters most for distribution), MobileSAM, PyTorch, OpenCV, Flask, colour-science, the Roboflow training dataset's own license, and any fonts chosen in the UI redo.
- **Licenses above are from my recollection, not yet checked against each project.** Verify each before writing the credits.

## Open questions
- [x] Dashboard kept or cut? — **kept** (2026-10-04)
- [x] Is "make it software" required? — **yes, required** (2026-10-04)
- [x] Does the website folder also lose Home/About/Results? — **leave `website/` untouched for now** (2026-10-04); revisit at the brainstorm once we know whether the software reuses those pages' HTML.
- [x] Do templates replace the camera-scan recommendation or sit alongside it? — **alongside** (2026-10-14): demographic template browsing is a second way in; the camera-scan flow is unchanged.
- [x] Anything in the voice message that differs from the above. — **done** (Kurt, 2026-10-15)

## Brainstorm decisions (2026-10-14)
- **Desktop software approach:** wrap the existing pages (Camera View, Color Recommendation, Dashboard) in an app window with the Python backend started behind it, packaged as a Windows `.exe`. Not a native rewrite.
- **Runs on other people's laptops, Windows only** (no Mac build).
- **GPU if available, CPU otherwise.** App detects an NVIDIA GPU at startup and falls back to CPU. Not CUDA-required.
- **Two packages from one codebase:** small CPU build to hand out, larger CUDA build for Kurt's RTX 3050 laptop. Rough size estimates (unmeasured): CPU ~1–1.3 GB unpacked / ~400–600 MB zipped; GPU ~5–6 GB / ~2.5–3.5 GB. Leave out training-only libraries (e.g. `roboflow`) to trim.
- **Model files** `best.pt` and `mobile_sam.pt` are git-ignored and must be bundled by hand.
- **Expect** a Windows "unknown publisher" warning (unsigned `.exe`).
- **Template source:** research-supported, built from the 10 demographic colour-preference papers ([[📚 Literature Review Master]] Theme 7). Labelled "research-supported tendencies", not "popular"/best-seller claims, since the papers give preferences, not popularity rankings. Optional later: small evaluator survey to back it up.
- **Claude Code setup:** Opus 5.5, medium effort; high only when stuck (e.g. packaging).

### Color templates — decisions (2026-10-14)
- **Template = named palette (~5 colours) per demographic**, shown alongside the camera-scan flow (not replacing it).
- **Source of the palettes: research-supported**, built from the demographic colour-preference papers ([[📚 Literature Review Master]] Theme 7). UI label: "research-supported tendency", not "most popular" — the papers show preference tendencies, not popularity rankings.
- **Example photos: openly licensed only** (e.g. Unsplash, Pexels, Wikimedia Commons), each credited in the licenses screen. **No Pinterest images** — copyright, and Pinterest's terms (as far as I know) prohibit automated scraping.
- **Pinterest allowed as research input only:** Kurt browses / uses Pinterest Trends by hand to see which palettes recur per group and cites it as supporting evidence; nothing is copied into the app. (Whether Pinterest Trends can filter by age/gender is unverified — check before citing.)
- The existing **reference-image upload** already lets a user supply their own Pinterest-style picture.

### UI redo — decisions (2026-10-14)
- **Direction: warm / design-studio** (soft neutral tones, rounded cards, interior-design-app feel) — Kurt's choice.
- **Colour-accuracy caution:** keep the background a near-neutral warm off-white, not a strong tint, and show paint swatches/previews against a neutral patch, so the surroundings don't skew how the recommended colours look.
- **Fonts: free, open-licensed, bundled inside the app** (works offline; each font listed on the licenses screen). Specific fonts not picked yet.
- Done as part of the desktop migration, applied to Camera View, Color Recommendation and Dashboard.

## Status (2026-10-15)
All five panel items are implemented in the desktop app (branch `desktop-app`, Stages 1–5 in the Build log below). `website/` is unchanged.

| Panel item | Where it landed | Commit |
|---|---|---|
| 1. Remove Home / About / Results | Not in the app; still on the website | `f959858` |
| 2. Website → desktop software | `AURA.exe`, CPU and CUDA builds | `f959858`, `dee9db1` |
| 3. Demographic templates | Color Recommendation → Browse Templates | `6f55029` |
| 4. UI and fonts | Warm theme, Fraunces + DM Sans bundled offline | `daa1ed8` |
| 5. Credit the licences | Licenses tab, `LICENSES.txt` + `licenses\` in each build | `40700ed` |

**Still open (needs Kurt / the group)**
- [x] Pushed `desktop-app` to GitHub at `ae6b972` (2026-10-15, Kurt confirmed). Pre-push checks: no secrets, no weights, no build output.
- [x] Merged into `main` as a fast-forward (`8b5e34c..ae6b972`, 2026-10-15, Kurt asked). GitHub now shows the repo licence as AGPL-3.0.
- [x] `LICENSE` file: **AGPL-3.0** for the software (Kurt delegated the decision, 2026-10-15). Vault notes and thesis text are not covered. Commit `ae6b972`.
- [x] Training images: about 40% the team's own camera photos, about 60% online, mostly Unsplash (Kurt, 2026-10-15). Credited on the Licenses screen and in `LICENSES.txt`.
- [x] Teammates (Reymon G. David Jr., Lester Usi) agreed to their names on the copyright line and to the AGPL-3.0 licence (Kurt, 2026-10-15).
- [x] App checked by Kurt after the UI redo: works (2026-10-15).
- [x] GPU zip backed up outside the laptop (too big for GitHub's 2 GB per-file limit) (Kurt, 2026-10-15).
- [x] Voice message: done (Kurt, 2026-10-15).
- [ ] **Ask the adviser** whether Holy Angel University has rules on who owns thesis software (would affect who may license the code). Kurt: no idea yet (2026-10-15).
- [ ] **Rotate the Roboflow API key** (it was pasted in a chat; also listed in [[Run 3 Retrain - Brief Overview]]). New key in Roboflow, delete the old one, keep the new one in Kaggle Secrets. The repo was checked and contains no key. Kurt will do it.
- [ ] **Test the CPU build on a second laptop** that has never had Python installed: unzip `AURA-CPU.zip`, run `AURA.exe` (also shows the real SmartScreen warning). Kurt will do it.
- [ ] **Thesis paper updates** for the desktop app: listed in [[📝 Writing Notes & Advisor Feedback]] under "2026-10-15".
- [ ] **GitHub Release `v2.0-desktop` — DRAFT created 2026-10-18, NOT published.** Title "AURA Desktop v2.0 (Windows, CPU build)", `AURA-CPU.zip` attached (asset checked by Kurt: correct), notes from `desktop/dist/RELEASE-NOTES.md` (checked: commit `ae6b972`, AGPL-3.0, SHA-256 `34e45fb8…1796`). The tag `v2.0-desktop` does not exist yet; GitHub creates it on `main` when the draft is published. **Kurt's decision 2026-10-18: hold off publishing for now**, because the zip contains `best.pt` and `mobile_sam.pt`, so publishing would make the trained model public. Also still sensible before publishing: the second-laptop test. Zip scan before upload: intact (3,476 files), no key files or key-like strings. To publish later: Releases → edit the draft → **Publish release**. If the zip is rebuilt, re-upload it and update the SHA-256 line.

## Handover (2026-10-18)
Checked against the repo and this note on 2026-10-18. **Everything lines up; no code is pending.**
- **Repo:** `main`, `desktop-app` and both GitHub branches are all at `ae6b972`. Stage commits: `f959858` (1), `dee9db1` (2), `6f55029` (3), `daa1ed8` (4), `40700ed` (5); then `1a5c985`, `66e47e1`, `ae6b972`.
- **Builds** (in git-ignored `desktop/dist/`): `AURA-CPU` 584 MB / 245 MB zipped, `AURA-GPU` 3.74 GB / 2.33 GB zipped. Both run without Python and offline, and ship `LICENSE.txt`, `LICENSES.txt` and `licenses\`.
- **Tests:** 6 suites pass (`test_credits`, `test_color_templates`, `test_desktop_shell`, `test_color_recommender`, `test_mask_correction`, `test_toolpath`).
- **Matches the brainstorm decisions:** Windows only; GPU if available, CPU otherwise; two builds from one recipe; templates alongside the scan; research-supported palettes labelled "tendency", not "popular"; openly licensed photos only (no Pinterest); warm design-studio theme with bundled open fonts; `website/` untouched; Dashboard kept.
- **Beyond the brainstorm (added during the build):** the repo is now licensed **AGPL-3.0** (needed because Ultralytics is AGPL) with the three teammates' names on the copyright line, and the training-dataset sources are credited. Template photos came only from Wikimedia Commons (14 photos); the plan had also allowed Unsplash and Pexels. Real sizes came in under the estimates.
- **Not committed on purpose (Kurt's own work):** the edited/new vault notes, `website/camera-view.html`, `website/results.html`, `website/assets/v3_result_1-6.jpg`.
- **GitHub Release draft** `v2.0-desktop` created 2026-10-18 and held back (not published) — see the checklist item in Status.
- **Still open:** the five unchecked items in the Status list above (adviser question on HAU software ownership, rotate the Roboflow key, test the CPU build on a laptop that never had Python, thesis-paper updates, optional GitHub Release). The `samples/` wall photos are also still pending, which keeps colour-template tuning against real rooms blocked.

## Build log

### Stage 1: app shell running from source (2026-10-14)
**Status:** done and tested on Kurt's laptop. Committed as `f959858`.

**What it is:** `python desktop/aura_desktop.py` opens an "AURA" window (pywebview on Edge WebView2). The Flask backend runs inside the same process on `127.0.0.1` at a port Windows picks, and the window shows the Dashboard. Closing the window stops the server, releases the webcam and ends the process.

**Changed / added**
- `desktop/aura_desktop.py` (new): launcher. Shows a "Starting AURA…" screen, then on a background thread imports the backend, loads the model, starts the server and opens the Dashboard. Logs to `%LOCALAPPDATA%\AURA\logs\aura-desktop.log` (previous run kept as `.log.1`). Auto-allows the camera for the app's own address only. Turns on downloads so "Download G-code" works. Hard-exits after the window closes so no python process is left behind.
- `desktop/ui/` (new): the app's own copies of `dashboard.html`, `color-recommendation.html`, `camera-view.html`, `nav.js` and `style.css`, copied from `website/` including Kurt's uncommitted browser-camera edits. App-only changes: the nav lists the three pages only; the API is always same-origin (no fallback to `localhost:5000`); error text says "close and reopen AURA" instead of `python backend/app.py`; camera source labels; the Dashboard **Inference Device** card now reads the device the model *actually* loaded on (it used to say "CUDA" whenever a GPU existed, even if the model was on the CPU).
- `backend/app_paths.py` (new): the one place that knows source layout vs. packaged layout. Packaged: pages come from the bundle (`sys._MEIPASS`), and weights from a `model\` folder next to `AURA.exe`.
- `backend/model_loader.py`, `backend/smart_select.py`: weights paths now come from `app_paths`. From source, nothing changes (`website/model/`).
- `backend/app.py`: `AURA_WEB_DIR` / `AURA_HOME_PAGE` env vars (defaults unchanged, so `python backend/app.py` still serves the whole website from `website/`); new `Camera.close()` with a bounded wait for shutdown.
- `desktop/requirements-desktop.txt`: `pywebview==6.2.1`, pinned exactly because the camera auto-permission wraps one pywebview internal.
- `backend/tools/test_desktop_shell.py`: 9 checks (paths from source and as a simulated packaged build, three-page set, website mode unchanged, 127.0.0.1 and free port, clean shutdown, camera origin guard, bounded camera close).
- `desktop/README.md`.
- `website/`: **not touched**.

**Verified (2026-10-14, RTX 3050 laptop)**
- Startup about 7 s to the Dashboard. Log: `Inference device: CUDA — cuda:0 (NVIDIA GeForce RTX 3050 Laptop GPU)`. Dashboard card: CUDA · 4 GB.
- Server listens on `127.0.0.1` only. `/index.html`, `/about.html` and `/results.html` return 404 in the app.
- Camera in the window: built-in **HP Wide Vision HD** and both EMEET USB cameras open at 1280×720 with no permission prompt. The live segmented feed works. "Backend camera" (OpenCV) also works.
- Close while streaming: exits in about 2.7 s, WebView2 child gone, port freed. Close during model load: exits in about 2.7 s, nothing left running.
- Tests: the new suite passes 9/9; `test_color_recommender`, `test_mask_correction` and `test_toolpath` still pass.

**Bug found and fixed during the stage:** the first Dashboard status poll timed out at startup because the startup device report probed the webcam at the same moment. The report now runs before the page opens.

**Known, deferred to later stages:** the app copies still load the Michroma font from Google Fonts (online), so offline it falls back to a system font. Bundled fonts come in Stage 4.

### Stage 2: Windows packages, CPU and CUDA (2026-10-14)
**Status:** both built and tested on Kurt's laptop. Committed as `dee9db1`.

**Measured sizes** (including `best.pt` and `mobile_sam.pt`; the earlier estimates were unmeasured):

| | CPU build (to hand out) | CUDA build (RTX 3050 laptop) |
|---|---|---|
| Unpacked | **581 MB** (estimate was 1–1.3 GB) | **3.74 GB** (estimate was 5–6 GB) |
| Zipped | **243 MB** (estimate was 400–600 MB) | **2.33 GB** (estimate was 2.5–3.5 GB) |
| Build time | ~3.5 min | ~6 min |

**How to build:** `py -3.11 desktop/build.py cpu --zip` or `... gpu --zip`. The output goes to `desktop/dist/AURA-CPU/` (or `AURA-GPU/`) plus a zip; all of it is git-ignored. One PyInstaller recipe (`desktop/aura.spec`) serves both builds. The only difference is which torch the clean build venv holds (`2.5.1+cpu` or `2.5.1+cu121`). The output is a folder (`AURA.exe` + `_internal\`), not a single file, so nothing is unpacked to temp on every launch. The weights are copied into `model\` next to `AURA.exe`. Each build carries `README-FIRST.txt` (how to start it, the unknown-publisher warning, camera privacy settings) and `BUILD-INFO.txt` (exact package versions and the git commit).

**Left out:** roboflow, pandas, tensorboard and pyserial are never installed in the build venvs. polars is excluded from the bundle, as are ultralytics' tracking and "solutions" modules.

**Problem found and fixed:** on the first CPU build, PyInstaller's scan imported `ultralytics.trackers`. That module calls `check_requirements("lap")` on import, and Ultralytics' auto-install pip-installed `lap` into the build venv. Inside the packaged app the same call would run "pip" with `AURA.exe` as the Python, i.e. relaunch the app. Fixes:
- trackers and solutions are excluded from the bundle
- `YOLO_AUTOINSTALL=false` and `YOLO_OFFLINE=true` are set at build time and inside the app
- `lap` was removed from the venv
- a new test check guards this (`test_desktop_shell.py` is now 10/10).

**Tested (2026-10-14)**
- **CPU build, without Python:** copied to a folder outside the project and started with Python removed from `PATH` and no `PYTHON*` variables. Ready in 12 s and logged `Inference device: CPU`. Of the 210 DLLs loaded, the only one from outside the app folder and `C:\Windows` was Windows' own WebView2 runtime. All endpoints returned 200 (segment 0.21 s, recommend-colors, toolpath, MobileSAM smart select 1.7 s, wand). `/index.html` returned 404. The built-in HP camera worked with no permission prompt. Closing the window ended the process, freed the port and left no `AURA.exe` behind.
- **CUDA build, same test:** ready in 11 s on `cuda:0`, RTX 3050. Segment 0.16 s, MobileSAM 0.69 s, clean exit.
- **CUDA build with the GPU hidden** (`CUDA_VISIBLE_DEVICES=-1`): falls back to `Inference device: CPU` and runs.
- **Not yet tested:** a second laptop that has never had Python installed. Nothing above depended on this machine's Python, but that is the real-world check. Kurt's laptop also cannot show the SmartScreen warning, because locally built files don't carry the "downloaded from the internet" mark; recipients will see it.

### Stage 3: colour templates screen (2026-10-14)
**Status:** done and tested in the app. Committed as `6f55029`.

**What it is:** Color Recommendation now opens with two tabs, **Scan a Room** (the existing flow, unchanged) and **Browse Templates** (new). There is one template per existing category (General, Child boy, Child girl, Teen, Adult man, Adult woman, Elderly). Each template has:
- a named palette of 5 colours, shown on a neutral grey mat
- one line per colour saying why, with its source
- 2 credited example photos
- caveats and full APA sources.

Each one carries the badge **"Research-supported tendency"**. **Scan my room for this group** switches to the scan flow with that category preselected.

**The palettes and their main sources**

| Template | Colours | Driven by |
|---|---|---|
| Natural Calm (General) | Warm White, Soft Sand, Sage Green, Terracotta, Walnut | Van der Voordt 2017 (white most preferred); Rapuano 2023 ("Nature" room rated best) |
| Sunny Play (Child boy) | Apricot Cream, Sunny Yellow, Tangerine, Sky Blue, Warm White | Hao & Guan 2025 (warm, bright, S≈25; boys more saturated); Jiang 2020 (older boys: blue) |
| Peach Garden (Child girl) | Peach Blush, Butter, Soft Coral, Rose Pink, Warm White | Hao & Guan 2025 (girls less saturated); Jiang 2020 (older girls: red hue) |
| Fresh Light (Teen) | Clean White, Light Blue, Blush, Light Yellow, Denim Blue | Jiang 2020 (top 3: light blue, light red, white; green disliked) |
| Slate & Walnut (Adult man) | Soft White, Slate Blue, Warm Grey, Walnut Brown, Mustard | Bogicevic 2018 (masculine set); Van der Voordt 2017 (white; brown; yellow) |
| Rose & Sea Glass (Adult woman) | Soft White, Dusty Rose, Soft Lavender, Sea Glass, Slate Blue | Bogicevic 2018 (women equally satisfied with both sets, so it mixes them) |
| Warm Linen (Elderly) | Warm Linen, Soft Apricot, Sage, Clay, Mist Blue | Li 2022 (low-sat, bright, warm); Torres 2020 (cool for bedrooms); Rapuano 2023 (nature) |

**How the research was used:** I read each paper's own abstract (via the Semantic Scholar and Crossref APIs) and, for Jiang 2020 and Van der Voordt 2017, the open-access full text (results tables). The vault summaries were not used on their own.
- **Same honesty rule as `CATEGORY_BIAS`:** the direction is cited, the exact shades are ours.
- **Bogicevic 2018:** the abstract names no colours. The masculine/feminine colour lists come from the lead author quoted in press coverage. This is stated on screen; the paper's full text has not been checked.
- **Left out:** Huang et al. 2009, still unverifiable. Yıldırım 2007 is a café study and informs no palette.

**Example photos:** 14 photos, all from Wikimedia Commons via its API. Licence and author were read from each file's own metadata. CC0 ×8, CC BY 2.0 ×3, CC BY-SA ×2, public domain ×1. Downloaded once, resized to 1024 px, bundled offline (1.4 MB). No Pinterest material and no scraping.
- **Dropped:** three otherwise-suitable photos from Commons user "Shixart1985". They are self-declared "own work" with no traceable source, so their licence could not be confirmed.
- **Also dropped:** one nursery photo showing other people's copyrighted posters.
- **Sources of what remains:** every photo traces to a Flickr upload with automated licence review, to Unsplash's pre-June-2017 CC0 era (with Wayback archives), or to a self-published Commons upload.

**Changed / added**
- `backend/color_templates.py` (new): palettes in CIE LCh, per-swatch sources, references, photo credits.
- `backend/app.py`: `GET /api/color-templates`.
- `desktop/ui/color-recommendation.html`: the tabs and the templates view (app copy only).
- `desktop/ui/assets/templates/` (new): the 14 photos.
- `backend/tools/test_color_templates.py` (new): 15 checks. Each palette must still follow its cited direction (boys more saturated than girls; teens less than children; no green for teens; elderly brighter, less saturated and mostly warm, with a cool bedroom option; men's set has blue, grey and dark brown; women's mixes both sets). It also checks that templates lean the same way as `CATEGORY_BIAS`, the paint band, that the hex shown matches the LCh described, the DOIs, photo licences and credits, and that no wording claims popularity.
- `desktop/README.md`: a templates section.

**Tested:** in the app window, all 7 tabs render, all photos load, and the hand-off button works. The rebuilt CPU package (583 MB, previously 581 MB) serves the templates and photos without Python. All 5 test suites pass (templates 15/15, shell 10/10, recommender 11/11, mask correction, toolpath).

**Side finding for the paper:** Yıldırım et al. (2007) — the vault flags its DOI as "not located". It is **https://doi.org/10.1016/j.buildenv.2006.07.037** (confirmed against Crossref: Building and Environment 42(9), 3233–3240).

### Stage 4: warm UI redo and bundled fonts (2026-10-15)
**Status:** done, tested, and committed as `daa1ed8` (2026-10-15). Stage 3 was committed first as `6f55029`.

**What it is:** the app's three pages and the nav bar now use a warm, light "design-studio" look:
- background `#F6F4F0`, a near-neutral warm off-white
- white cards with 16 px rounded corners and a soft shadow
- warm charcoal text and a terracotta accent (`#A4583A`) for buttons, the active nav tab and focus rings
- pill-shaped nav tabs and a serif "AURA" wordmark.

The Michroma font from Google Fonts is gone. Both fonts now load from inside the app, so it works fully offline. Only the app copies in `desktop/ui/` changed; `website/` is untouched.

**Colour-accuracy rule, as applied**
- The page background stays near-neutral.
- Swatches on the Scan tab sit on white cards (neutral). Template palettes keep their neutral grey mat (`#D6D6D3`).
- Camera frames and photos sit on a neutral grey panel (`#E3E2DF`).
- The toolpath plot keeps a dark background, now neutral charcoal `#2B2A28` instead of navy, so the green, red and amber path lines stay readable.
- The data colours drawn over camera images (green wall, amber obstacles, red travel, sky-blue smart-select marker) are unchanged.

**Fonts (for the Stage 5 credits screen)**

| Font | Used for | Author | Licence | Source |
|---|---|---|---|---|
| **Fraunces** | Headings, "AURA" wordmark | The Fraunces Project Authors (Undercase Type: Phaedra Charles, Flavia Zimbardi) | SIL Open Font License 1.1 | https://github.com/undercasetype/Fraunces |
| **DM Sans** | Body text, buttons, labels | The DM Sans Project Authors (Colophon Foundry, commissioned by Google) | SIL Open Font License 1.1 | https://github.com/googlefonts/dm-fonts |

- **Why Fraunces:** a soft, warm "old-style" serif made for display sizes, which gives the headings the interior-design-magazine feel without looking technical.
- **Why DM Sans:** a clean, low-contrast sans-serif that stays readable at the small sizes the app uses for labels, captions and numbers on the Dashboard.
- **Files:** Latin + Latin Extended `.woff2` subsets, taken from the Fontsource 5.3.0 variable packages on npm (`@fontsource-variable/fraunces`, `@fontsource-variable/dm-sans`), which repackage the Google Fonts builds. Licence: the packages' `license` field says OFL-1.1, and the bundled `LICENSE` texts carry the copyright lines above. Both licence texts ship next to the fonts (`desktop/ui/assets/fonts/OFL-Fraunces.txt`, `OFL-DMSans.txt`). Total 220 KB.

**Changed / added**
- `desktop/ui/assets/fonts/` (new): 6 font files, `fonts.css` (the local `@font-face` rules), 2 licence texts.
- `desktop/ui/style.css`: the Google Fonts import replaced with the local `fonts.css`; new theme colours and fonts at the top; dark-theme colours remapped (borders, tints, overlays, status text darkened so it stays readable on light); card shadow, rounder corners, pill nav tabs.
- `desktop/ui/color-recommendation.html`: the page's own border, shadow and focus-ring colours remapped. The colour wheel's marker ring is now charcoal instead of navy.
- `desktop/ui/camera-view.html`: 4 canvas fill/stroke colours changed from navy to neutral charcoal (toolpath plot only). No logic changed.
- `desktop/README.md`: a "Look and fonts" section.

**Tested (2026-10-15)**
- **From source, in the app window:** the Dashboard renders in the new look with both fonts. The Inference Device card shows CUDA · RTX 3050 · 4 GB as before.
- **Same server, all pages driven automatically:** this used headless Edge (the same engine as the app window), with every non-local address blocked.
  - Dashboard, Camera View, Scan a Room, Browse Templates: **0 requests to the internet**, 0 failed loads, Fraunces and DM Sans both report "loaded" on every page.
  - Uploading a wall photo works on: the Scan result (swatches + recoloured preview), Camera View Upload/Playback, Toolpath (plot + G-code), and the mask editor with the brush and smart-select tools switching on. No script errors.
- **Rebuilt CPU package:** **583 MB unpacked, 244 MB zipped** (Stage 3: 583 MB / 243 MB; the fonts add about 0.2 MB). Started `AURA.exe` with Python removed from `PATH`: ready in about 5 s on CPU. With the internet blocked, all four views loaded the fonts from the package and made no outside requests. Closing the window left no `AURA.exe` running.
- All 5 test suites pass (templates 15/15, shell 10/10, recommender 11/11, mask correction, toolpath).

**Not checked by me:** the live camera feed inside the app window. The automated browser has no camera permission, and the packaged window could not be brought to the front for a screenshot. The camera code itself was not touched (the only Camera View changes are 4 colour values in the toolpath plot), so Kurt should open Camera View once in the app to confirm.

### Stage 5: Licenses screen and LICENSES file (2026-10-15)
**Status:** done, tested, and committed as `40700ed` (2026-10-15).

**What it is**
- **Licenses screen:** a fourth nav tab. It shows:
  - the Ultralytics AGPL-3.0 notes, highlighted at the top
  - "How to see the source"
  - 12 main components, each with licence, copyright, project and licence links
  - the 2 fonts
  - the training data
  - all 14 template photos, with author, licence and a link to the original file
- **In every build, next to `AURA.exe`:**
  - `LICENSES.txt`: the same credits, plus every Python package that actually shipped (50 in the CPU build), with version and licence
  - a `licenses\` folder: each shipped package's own licence/notice files, Python's licence and the two font licences (1.5 MB).

**How licences were verified:** none from memory.
- **Package licences:** read from each package's own metadata in the CPU build venv, i.e. exactly what is bundled.
  - ultralytics 8.4.90: AGPL-3.0
  - torch 2.5.1: BSD-3-Clause
  - torchvision 0.20.1: BSD
  - opencv-python 5.0.0.93: Apache 2.0
  - Flask 3.1.0: BSD
  - colour-science 0.4.7: BSD-3-Clause
  - numpy 2.4.4: BSD-3-Clause AND 0BSD AND MIT AND Zlib AND CC0-1.0
  - pywebview 6.2.1: BSD-3-Clause
  - PyInstaller 6.22.3: GPL-2.0-or-later with the Bootloader Exception
- **From the repositories' LICENSE files via the GitHub API:** MobileSAM (Apache-2.0) and Ultralytics (AGPL-3.0).
- **Copyright lines** come from the packages' own LICENSE files.
- **Ultralytics' own README** says both its software and its models are offered under AGPL-3.0 or a paid Enterprise License. That is why `best.pt` is also listed as AGPL-3.0.
- **Found during the check, now credited:**
  - FFmpeg (LGPL-2.1) ships inside OpenCV as `opencv_videoio_ffmpeg500_64.dll`
  - the Python 3.11 runtime (PSF-2.0) and Microsoft's Visual C++ runtime DLLs
  - nvidia-ml-py (BSD), which Ultralytics pulls in even in the CPU build.

**AGPL-3.0 obligations (as stated on the screen):** AURA includes Ultralytics, so when AURA is distributed the AGPL-3.0 applies to it as a whole:
- recipients must be able to get the complete source, including build scripts, for the exact version they got, at no charge
- they get the same rights (use, study, change, share)
- notices must be kept and the AGPL text included (it is, in `licenses\ultralytics-8.4.90\`).

Source: https://github.com/eotrut/thesis (public). `BUILD-INFO.txt` names the commit.

**Which packages count as "shipped":** taken from PyInstaller's own inventories of what it packed (`PYZ-00.toc`, `COLLECT-00.toc`). Build-only tools (pip, PyInstaller's analysis code) and the excluded polars are therefore not listed. The PyInstaller bootloader inside `AURA.exe` is listed.

**Changed / added**
- `backend/credits.py` (new): the credits data and the `LICENSES.txt` text. Photo credits are read from `color_templates.PHOTOS`, not copied.
- `backend/app.py`: `GET /api/credits`.
- `desktop/ui/licenses.html` (new) and `desktop/ui/nav.js` (Licenses tab).
- `desktop/write_licenses.py` (new): run by `build.py` with the build venv's Python; writes `LICENSES.txt` and `licenses\`.
- `desktop/build.py`: the old "copy LICENSES.txt if present" hook is replaced by that step.
- `backend/tools/test_credits.py` (new, 10 checks): every required component is credited; each stated licence still matches the installed package's metadata; the AGPL notes and source link match `git remote`; every bundled font and photo is credited and nothing extra; the API; the page is wired in and loads nothing online; the text covers everything; the build writer lists the right packages and copies the AGPL, Python and font licence texts.
- `backend/tools/test_desktop_shell.py`: the page set now includes `licenses.html` (app-only; `website/` still unchanged).
- `desktop/README.md`: a Licenses section and the new test.

**Tested (2026-10-15)**
- **From source, headless Edge with the internet blocked:** 12 components, 2 fonts and 14 photos render; 0 outside requests; 0 script errors; Licenses tab highlighted. One bug was fixed: an empty error box showed under the title.
- **Rebuilt CPU package: 584 MB unpacked, 245 MB zipped** (Stage 4: 583 / 244). Started `AURA.exe` with Python removed from `PATH`: ready in about 4 s. The Licenses page and all other pages load with no outside requests, photos are served from the package, and the window closed cleanly.
- All 6 test suites pass (credits 10/10, templates 15/15, shell 10/10, recommender 11/11, mask correction, toolpath).

**Open items for Kurt**
1. **The repo has no LICENSE file.** To actually meet the AGPL when handing AURA out, the project's own code needs to be released under AGPL-3.0, normally with a `LICENSE` file at the repo root. That is the group's call (and possibly the university's), so it was not added.
2. **Training images:** the screen says the dataset is the team's Roboflow project `aura-thesis/wall-instance` v4, annotated by the team, and not shipped in the app. Where the photos themselves came from is not recorded in the vault, and Roboflow Universe refused an automated read (403). If any images came from elsewhere (stock sites, other datasets), they should be credited too.
3. **GPU build** not rebuilt. It gets `LICENSES.txt` on its next build. The screen already notes that it bundles NVIDIA's CUDA/cuDNN libraries under NVIDIA's terms.
4. **Clicking the outside links** (project / licence / photo pages) inside the app window was not tested by automation. They use the same `target="_blank"` method as the Stage 3 DOI links.

### After Stage 5: docs, build fixes, licence (2026-10-15)
**Status:** committed (`1a5c985`, `66e47e1`, `ae6b972`) and pushed to `origin/desktop-app`.

**What changed**
- **Root `README.md`:** now covers the desktop app (folder table, a short run/build section, all 6 test suites) and has a **License** section.
- **`README-FIRST.txt`** (shipped in every build): explains the Licenses tab, `LICENSES.txt`, AURA's own AGPL-3.0 licence and where the source is.
- **`BUILD-INFO.txt` fix:** every build used to say "+ uncommitted changes" because of untracked test logs in `backend/tools/test_logs/`, which are never bundled. They are now ignored for that flag. This matters because the AGPL note tells recipients the recorded commit is their source.
- **Licence (`LICENSE`, AGPL-3.0):**
  - Kurt asked Claude to decide. AGPL-3.0 is the only free option that allows handing out an app containing Ultralytics; the alternative is Ultralytics' paid Enterprise License.
  - The text is the unmodified FSF file from gnu.org (identical to Ultralytics' copy).
  - It covers the **software** (`backend/`, `desktop/`, `website/`, scripts). The vault's research notes and thesis text are **not** covered and remain the authors'. Third-party photos, fonts and packages keep their own licences.
  - Copyright line: Kurt Robyn A. Manabat, Reymon G. David Jr. and Lester Usi (names from the website's About page).
  - Builds now ship it as `LICENSE.txt` next to `AURA.exe`.
- **Dataset credit:** "about 40% photographed by the AURA team with its own camera; about 60% collected online, mostly from Unsplash (Unsplash License)". Unsplash's terms were read from unsplash.com/license: free to use and modify, attribution appreciated but not required; banned only are selling unmodified photos and building a competing photo service. Training data is not shipped in the app.
- **Tests:** `test_credits.py` also checks that the repo `LICENSE` is the AGPL text, that the README carries the copyright line, that builds ship `LICENSE.txt`, and that the image sources are credited.

**Sanity check (2026-10-15, both builds rebuilt from a clean commit)**

| | CPU | GPU |
|---|---|---|
| Size, unpacked / zipped | 584 MB / 245 MB | 3.74 GB / 2.33 GB |
| Start without Python | 21 s, CPU | 25 s, `cuda:0` |
| Inference per frame | 280 ms | 144 ms |

- With the internet blocked, all pages, both fonts and the Licenses page load in both builds.
- Scan, segmentation, toolpath, G-code, brush and smart select all work.
- Closing the window leaves nothing running.
- The zips are complete; the CPU zip passed its checksum test.
- All 6 test suites pass.
- No commit touches `website/` or hardware files.

**What to know about the AGPL, in plain words:** anyone may use, copy, change and share AURA's code, including commercially. Anyone who hands out AURA or a changed version must also hand out (or link) its complete source under the same licence. If HAU has rules about who owns thesis software, it is worth a quick check with the adviser.

### Stage 6: UI refinement and rig numbers synced (2026-12-29)
**Status:** done in the source files, not committed to git. `AURA.exe` in `desktop/dist` is still the 2026-10-16 build with the old 1371.6 × 2743.2 mm travel, so rebuild it before using or handing it out.

- **One source for the rig numbers.** `/api/status` has a new `machine` block taken from the planner's own constants: travel 900 × 2489.2 mm, margin 50 mm, spray width 25 mm, markers 1371.6 × 2743.2 mm. The app reads them from there. New settings: `AURA_MARKER_WIDTH_MM`, `AURA_MARKER_HEIGHT_MM`.
- **Dashboard:** new Rig Setup card; "Robot Status" is now "AI Engine" (it only ever reported the model and camera); the placeholder 0% Painting Progress is now "Robot: Not connected".
- **Toolpath:** the calibration form starts at the taped marker size instead of 1000 × 1000 mm; the reach is drawn in blue once calibrated; uncalibrated photos keep their shape; uncalibrated downloads get `_UNCALIBRATED` in the file name; tall plans fit on one screen.
- **Camera View buttons renamed** (Kurt, 2026-12-29): Pre-Painting / During Painting / Post-Painting are now Original / Wall only / Wall + obstacles. App only; `website/` keeps the old names. Check the paper and its screenshots for the old names.
- **Wording:** removed text saying the gantry does not exist and that nothing clips the path.
- **Checked** with `samples/wall_01_front_normal.jpg` and `best.pt` on CPU: calibrated plan 118 rows, 1.844 m² paintable from one position; its G-code passes the `serial_ctrl.py` dry run. `test_desktop_shell` and `test_serial_ctrl` pass. Not yet opened in the real app window.
- **Seen in that photo:** the model marks a thin false obstacle across the middle of the wall, which would leave an unpainted strip. Fix with Correct mask.
- **Provisional numbers:** Y is rail length, not measured travel; the margin and spray width are placeholders.

### Stage 7: UI redesign (2026-12-29)
**Status:** done in the source files on branch `ui-refinement`, not pushed. `AURA.exe` has not been rebuilt, so it still shows the old screens.

**Three proposals, one private mockup page:** A "Workbench" (picture left, controls right, side menu), B "Guided job" (one step at a time), C "Wall first" (controls floating over the photo). **Kurt picked** A for the Dashboard, B for Color Recommendation plus a side-by-side comparison, and A for the Toolpath.

**Rule added by Kurt:** a screen shows only what helps with the next step. Technical figures go into one closed "Details" section per screen.

**What changed**
- **All pages:** side menu with Live Feed, Upload / Playback and Toolpath as their own links; Licenses at the bottom; one set of self-drawn icons instead of emoji; start screen in the app's colours.
- **Dashboard:** two start buttons and three status lines (AI, camera, robot). Warns when the backup model is running.
- **Color Recommendation:** Room photo, Preferences, Your palette. Original and recoloured wall side by side, uncropped, with a small picture of the wall in each suggested colour.
- **Camera View:** picture left, controls right, no page scrolling at full size. The mask editor shows the whole photo beside its tools. The made-up mask shapes on video clips are gone.
- **Take photo in Toolpath** (Kurt, same day): shows the camera to aim with, takes one still, switches the camera off and plans from the still. Planning is never done on live video.
- **Bugs fixed:** Download could save the previous photo's G-code under the new photo's name; cancelling corner picking lost the calibration; Live Feed hid AI errors; a late answer for an old photo could replace a newer one.

**Checked** in the real app window with `samples/wall_01_front_normal.jpg`: calibrated plan 118 rows, 1.850 m²; brush and smart select; colour scan, templates, error messages, keyboard focus, text contrast, narrow windows. The desktop shell, credits, colour template, mask correction and toolpath tests pass.

**Still open**
- Live Feed was tested with a stand-in picture. Try it with the real webcam, including "Backend camera".
- **Take photo** in Toolpath was tested with a stand-in camera only. Try it with the real one. The photo is not saved to disk.
- The colour logic names the brown `#73634B` "Forest Green".
- Y travel, margin and spray width are still provisional.
- `style.css` still carries unused rules from the website copy.
- Rebuild `AURA.exe` before handing it out.
