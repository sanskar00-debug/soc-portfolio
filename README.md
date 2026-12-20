# Sanskar D. Muneshwar — SOC Analyst Portfolio & Application Packet

## What's Inside
- **`index.html` / `styles.css` / `script.js`** — Interactive SOC Analyst & Detection Engineering portfolio (dark command-center theme + light-mode toggle, live artifact console, **interactive Threat Detection Radar**, filterable project grid with case-study modals, verified KC7 Cyber & TryHackMe lab cards, copy-to-clipboard actions, mobile responsive).
- **`data/labs.json`** — Single source of truth for KC7 Cyber & TryHackMe stats, rooms, progress bars, and `lastUpdated` (with built-in offline fallback HTML).
- **`data/projects.json`** — Single source of truth for all portfolio projects and case-study modals (**add future projects in 15 seconds without editing HTML!**).
- **`scripts/sync_labs.py` & `.github/workflows/sync-labs.yml`** — **Zero-API-key daily auto-tracker** (runs every morning at **08:00 AM IST / 02:30 UTC** + manual trigger). Reads your public KC7 Cyber, TryHackMe, and GitHub pages via headless Chromium + GitHub public API and commits updates automatically only when values change.
- **`.gitignore`** — Keeps your repository clean of temporary/local files.
- **`assets/Sanskar_Muneshwar_SOC_Analyst_Resume.pdf`** — 1-page, single-column ATS-friendly PDF resume (linked directly to the portfolio's Download Resume buttons).
- **`resume/Sanskar_Muneshwar_SOC_Analyst_Resume.html`** — Editable print-ready HTML source for the resume.
- **`resume/Sanskar_Muneshwar_Resume_ATS.md`** — Plain-text Markdown resume for LinkedIn or portal copy-paste.
- **`cover-letter/Sanskar_Muneshwar_Universal_Cover_Letter.pdf`** — 1-page matching Universal Cover Letter PDF.
- **`cover-letter/Sanskar_Muneshwar_Universal_Cover_Letter.html`** — Editable HTML source (edit the 5 `[bracketed]` fields, then Chrome → Print → Save as PDF).
- **`cover-letter/Sanskar_Muneshwar_Universal_Cover_Letter.md`** — Copy-paste Markdown version with a 30-second tailoring guide.

## Deploy Your Portfolio Free (2 Minutes)
### Option 1: GitHub Pages *(Recommended — unlocks daily auto-tracking!)*
1. Create a repo (or push directly into your `my-portfolio` / `soc-portfolio` repo) including the hidden `.github/workflows/sync-labs.yml` folder.
2. Go to **Settings → Pages → Deploy from branch (`main`, `/root`) → Save**.
3. Go to **Settings → Actions → General → Workflow permissions → Read and write permissions → Save** so the daily tracker can commit updated stats automatically.

### Option 2: Netlify / Vercel
Connect your GitHub repo to Netlify or Vercel (zero build step) so whenever the GitHub Action commits fresh daily JSON stats, your live site redeploys automatically!

## Daily Auto-Tracking (Zero API Keys Needed)
- Runs automatically every day at **08:00 AM IST** (`02:30 UTC`).
- Trigger anytime manually via **GitHub → Actions → Daily Portfolio Tracker (No API Keys) → Run workflow**.
- Tracks **KC7 Cyber** (level, rank, points, solved, streak, career path), **TryHackMe** (Top %, completed rooms, streak), and **GitHub** (total public repo count) — safely keeping yesterday's verified values if a site ever rate-limits.
- The TryHackMe badge card renders natively from `data/labs.json` so recruiters never see TryHackMe's broken/rate-limited iframe error box.

## Adding Future Projects (15 Seconds — No HTML Editing!)
Open **`data/projects.json`** and add a new object to `"projects"`:
```json
{
  "id": "my-new-tool",
  "category": "detection",
  "badge": "Detection Rule",
  "badgeTone": "cyan",
  "lang": "Python · Splunk",
  "title": "My New SOC Tool",
  "summary": "Short 1-2 line description.",
  "impact": "Key measurable result",
  "tags": ["Splunk", "Python"],
  "primaryLabel": "Case Study",
  "ctaLabel": "GitHub",
  "ctaUrl": "https://github.com/sanskar00-debug/my-new-tool",
  "caseStudy": {
    "category": "DETECTION ENGINEERING",
    "problem": "What problem it solves.",
    "architecture": "[Input] -> [Engine] -> [Alert Output]",
    "highlights": ["Key highlight 1", "Key highlight 2"],
    "repo": "https://github.com/sanskar00-debug/my-new-tool"
  }
}
```
Commit & push — the new card, filter count (`All (9)`), and interactive Case Study modal appear automatically!

## Updating Your Resume / Cover Letter
1. Open the `.html` file in any text editor, make your edit, and save.
2. Open it in Chrome/Edge, press `Ctrl+P`, select **Save as PDF**, set **Margins: None** (the stylesheet defines exact print margins), and uncheck **Headers and footers**.
3. Overwrite `assets/Sanskar_Muneshwar_SOC_Analyst_Resume.pdf` so the portfolio download button serves your latest version.
