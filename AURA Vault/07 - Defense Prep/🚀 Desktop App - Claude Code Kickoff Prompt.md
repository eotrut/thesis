---
tags: [defense, desktop-app, claude-code, prompt]
created: 2026-10-14
status: ready to paste
---
# 🚀 Desktop App — Claude Code Kickoff Prompt

> [!info] Related
> [[🎯 Prototype Defense - Panel Recommendations (Oct 2026)]] (all decisions live there) · [[🔌 Backend API & Web Integration]] · [[🎨 Color Recommendation Module]]

**How to use:** open Claude Code in the repo root, pick **Opus 5.5, medium effort** (switch to high only if packaging keeps failing), and paste everything in the block below. Do the five stages **one at a time** and commit after each.

````text
Read AURA Vault/07 - Defense Prep/🎯 Prototype Defense - Panel Recommendations (Oct 2026).md first. It holds every decision. Do not re-decide anything in it.

GOAL
Turn AURA's website into Windows desktop software for the panel's requirement, WITHOUT deleting or breaking website/ (it stays in the repo, untouched except where stated). Hardware is unchanged.

KEY FACTS ABOUT THE CURRENT CODE
- backend/app.py is a Flask server that also serves website/ as static files (WEBSITE_DIR, PROJECT_ROOT-relative). Default HOST is 0.0.0.0 and PORT 5000 (env AURA_HOST / AURA_PORT).
- backend/model_loader.py already picks CUDA if available and falls back to CPU. Weights: website/model/best.pt, fallback yolov8n-seg.pt at project root, plus website/model/mobile_sam.pt for smart select. These .pt files are git-ignored and must be bundled by hand.
- Pinned stack: Python 3.11, torch 2.5.1 (+cu121), ultralytics 8.4.90, numpy 2.x, opencv-python 5.x. Respect the version-mismatch notes in backend/requirements.txt. torch/torchvision/torchaudio must always be upgraded together with matching builds.

DECISIONS TO IMPLEMENT
1. Approach: wrap the existing pages in a desktop window (e.g. pywebview) with the Flask backend started in the background, packaged as a Windows .exe (PyInstaller). Not a native rewrite.
2. Pages in the app: Camera View, Color Recommendation, Dashboard ONLY. Home, About and Results are not in the app.
3. Runs on OTHER people's Windows laptops (no Mac). Must work with no Python installed and no NVIDIA GPU.
4. GPU if available, CPU otherwise. Two packages from ONE codebase: a small CPU-only build to hand out and a CUDA build for Kurt's RTX 3050 laptop. Estimated sizes (unmeasured): CPU ~1-1.3 GB unpacked / 400-600 MB zipped; GPU ~5-6 GB / 2.5-3.5 GB. Exclude training-only libraries (e.g. roboflow) from the build. Report the real sizes after building.
5. Color Recommendation: add demographic TEMPLATES alongside the existing camera-scan flow (do not replace it). A template = a named palette (~5 colours) per category, using the existing 7 categories. Palettes are research-supported, derived from the demographic literature in AURA Vault/02 - Research/📚 Literature Review Master.md (Theme 7). Label them "research-supported tendency", NOT "most popular". Each template shows a few openly licensed example photos (Unsplash / Pexels / Wikimedia Commons only) with credit. NO Pinterest images, no scraping.
6. UI redo: warm / design-studio look (soft neutrals, rounded cards). Keep the background a near-neutral warm off-white and show paint swatches on a neutral patch so surroundings do not skew perceived colour. Use free open-licensed fonts bundled inside the app (offline), applied to Camera View, Color Recommendation and Dashboard.
7. Licenses screen + a LICENSES/NOTICE file crediting everything bundled: Ultralytics YOLOv8, MobileSAM, PyTorch, OpenCV, Flask, colour-science, pywebview/PyInstaller, fonts, the training dataset, and the template photos. VERIFY each license from the package's own metadata/repo rather than trusting memory. Ultralytics is believed to be AGPL-3.0, which matters for distribution: flag the obligations and the GitHub source link in the credits instead of guessing.

KNOWN TRAPS (handle explicitly)
- PyInstaller changes file paths: PROJECT_ROOT / WEBSITE_DIR / model paths must resolve from the bundled resource directory when frozen (sys._MEIPASS), and models must be found next to the exe.
- For the desktop app, bind the server to 127.0.0.1 on a free port, not 0.0.0.0.
- Starting a Flask server inside the app: shut it down when the window closes; no orphan python processes.
- Camera access must work in the wrapped window on a laptop with only a built-in webcam.
- Unsigned exe triggers a Windows "unknown publisher" warning: expected, document it in the README.
- Add a startup check that prints/logs which device (CPU/CUDA) is in use, and shows it on the Dashboard (the Dashboard already has an Inference Device card).

WORK IN THIS ORDER (stop after each stage, show me what changed, wait for my OK, commit separately):
 Stage 1: app shell running from source on my laptop.
 Stage 2: PyInstaller CPU build AND CUDA build; test the CPU build on a machine without Python (or a clean venv). Report sizes.
 Stage 3: colour templates screen.
 Stage 4: warm UI redo + bundled fonts.
 Stage 5: licenses screen + LICENSES file.

RULES
- Keep existing tests passing (backend/tools/test_*.py) and add tests for new logic.
- Do not touch hardware/firmware files. Do not remove website/ files in this task.
- Explain any technical term in plain language before relying on it; I am newer to packaging and desktop-app vocabulary. Give a one-paragraph TL;DR at the top of each stage report.
- After each stage, append what was done to the vault note 🎯 Prototype Defense - Panel Recommendations (Oct 2026).md under a "Build log" heading.
````

## Reminder
`samples/` wall photos (8–12 shots, masking-tape X on all 4 corners) are still pending — unrelated to this build, but they're what the colour-template tuning will eventually need.
