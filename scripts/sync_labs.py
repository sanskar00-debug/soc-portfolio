"""Zero-API-key daily tracker for KC7 Cyber, TryHackMe, and GitHub.

Runs automatically every morning via GitHub Actions (no secrets or API keys needed).
Uses only public profile pages / public GitHub API and fails gracefully: if any
site rate-limits or changes layout, that section keeps its previous verified value
instead of breaking the build or wiping your data.
"""

from __future__ import annotations

import datetime as dt
import json
import pathlib
import re
import sys
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
LABS_PATH = ROOT / "data" / "labs.json"
PROJECTS_PATH = ROOT / "data" / "projects.json"

THM_PROFILE_URL = "https://tryhackme.com/p/zerotw02"
KC7_PROFILE_URL = "https://kc7cyber.com/profile/Zero-two02"
GITHUB_USER_URL = "https://api.github.com/users/sanskar00-debug"


def load_json(path: pathlib.Path) -> dict:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def save_json(path: pathlib.Path, data: dict) -> None:
    with path.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")


def sync_github_repo_count(projects: dict) -> bool:
    """Refresh public repository count automatically using GitHub's free public API."""
    req = urllib.request.Request(
        GITHUB_USER_URL,
        headers={"User-Agent": "sanskar-soc-portfolio-daily-sync/1.0"},
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            user = json.loads(resp.read().decode("utf-8"))
        count = user.get("public_repos")
        if isinstance(count, int) and count > 0 and projects.get("githubRepoCount") != count:
            projects["githubRepoCount"] = count
            print(f"[OK] GitHub public_repos updated -> {count}")
            return True
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        print(f"[WARN] GitHub sync skipped: {exc}")
    return False


def parse_kc7_text(text: str, kc7: dict) -> bool:
    """Extract key public stats from rendered KC7 Cyber profile text."""
    changed = False
    patterns = {
        "level": (r"Level\s+(\d+)", lambda m: int(m.group(1))),
        "globalRank": (r"#([\d,]+)", lambda m: f"#{m.group(1)}"),
        "points": (r"([\d,]+)\s*(?:total\s+)?points", lambda m: m.group(1)),
        "questionsSolved": (r"(\d+)\s*questions?\s+solved", lambda m: int(m.group(1))),
        "streakDays": (r"(\d+)\s*-?\s*days?\s+streak", lambda m: int(m.group(1))),
    }
    for key, (pattern, transform) in patterns.items():
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            val = transform(match)
            if kc7.get(key) != val:
                kc7[key] = val
                changed = True
                print(f"[OK] KC7 {key} updated -> {val}")

    path_match = re.search(r"(\d+)\s+of\s+(\d+)\s+modules", text, re.IGNORECASE)
    if path_match:
        done, total = int(path_match.group(1)), int(path_match.group(2))
        cp = kc7.setdefault("careerPath", {"name": "Security Analyst I", "completed": done, "total": total})
        if cp.get("completed") != done or cp.get("total") != total:
            cp["completed"], cp["total"] = done, total
            changed = True
            print(f"[OK] KC7 careerPath updated -> {done}/{total}")
    return changed


def parse_thm_text(text: str, thm: dict) -> bool:
    """Extract key public stats from rendered TryHackMe profile innerText.

    TryHackMe concatenates numbers directly before labels in innerText, e.g.:
      "Top 30%Ranking"
      "9Highest streak"
      "SilverHighest league"
      "223 events in the last year"
    """
    changed = False

    # Ranking: e.g. "Top 30%Ranking" or "Top 12%"
    top_match = re.search(r"(Top\s+\d+%)(?:\s*Ranking)?", text, re.IGNORECASE)
    if top_match:
        val = top_match.group(1).title()
        if thm.get("ranking") != val:
            thm["ranking"] = val
            changed = True
            print(f"[OK] THM ranking updated -> {val}")

    # Highest streak: e.g. "9Highest streak" or "9 days highest streak"
    streak_match = re.search(
        r"(\d+)\s*(?:days?\s*)?Highest\s*streak|Highest\s*streak\s*[:\-]?\s*(\d+)",
        text,
        re.IGNORECASE,
    )
    if streak_match:
        val = int(streak_match.group(1) or streak_match.group(2))
        if val > 0 and thm.get("bestStreakDays") != val:
            thm["bestStreakDays"] = val
            changed = True
            print(f"[OK] THM bestStreakDays updated -> {val}")

    # Yearly events: e.g. "223 events in the last year"
    events_match = re.search(r"([\d,]+)\s+events\s+in\s+the\s+last\s+year", text, re.IGNORECASE)
    if events_match:
        val = int(events_match.group(1).replace(",", ""))
        if val > 0 and thm.get("yearlyEvents") != val:
            thm["yearlyEvents"] = val
            changed = True
            print(f"[OK] THM yearlyEvents updated -> {val}")

    # League: e.g. "SilverHighest league"
    league_match = re.search(r"(Bronze|Silver|Gold|Platinum|Diamond|Sapphire|Ruby|Onyx)\s*Highest\s*league", text, re.IGNORECASE)
    if league_match:
        val = f"{league_match.group(1).title()} League"
        if thm.get("league") != val:
            thm["league"] = val
            changed = True
            print(f"[OK] THM league updated -> {val}")

    # Rank title: e.g. "0x3 Pathfinder"
    rank_title_match = re.search(r"(0x[0-9a-fA-F]+\s+[A-Za-z]+)", text)
    if rank_title_match:
        val = rank_title_match.group(1).strip()
        if thm.get("rankTitle") != val:
            thm["rankTitle"] = val
            changed = True
            print(f"[OK] THM rankTitle updated -> {val}")

    return changed


def count_thm_completed_rooms(page, thm: dict) -> bool:
    """Click TryHackMe's 'Show all' button in the Rooms section and count every unique room."""
    try:
        # Locate the "Show all" button near Rooms / Completed
        show_all = page.locator("button:has-text('Show all'), a:has-text('Show all')").first
        if show_all.count() == 0:
            print("[INFO] THM 'Show all' rooms button not found.")
            return False

        show_all.scroll_into_view_if_needed()
        show_all.click(timeout=10000)
        page.wait_for_timeout(1500)

        seen_hrefs: set[str] = set()
        for page_idx in range(1, 25):  # safe upper bound
            # Collect room links inside dialog/modal first; fallback to full page if no role=dialog
            dialog = page.locator("[role='dialog']").first
            scope = dialog if dialog.count() > 0 else page
            hrefs = scope.eval_on_selector_all(
                "a[href*='/room/']",
                "els => els.map(e => e.getAttribute('href') || '').filter(Boolean)",
            )
            before = len(seen_hrefs)
            for h in hrefs:
                seen_hrefs.add(h.split("?")[0].rstrip("/"))

            next_btn = scope.locator("button:has-text('Next')").first
            if next_btn.count() == 0 or not next_btn.is_enabled() or (page_idx > 1 and len(seen_hrefs) == before):
                break
            next_btn.click(timeout=8000)
            page.wait_for_timeout(1200)

        total = len(seen_hrefs)
        print(f"[INFO] THM completed rooms counted from modal: {total}")
        if total > 0 and thm.get("roomsCompleted") != total:
            thm["roomsCompleted"] = total
            print(f"[OK] THM roomsCompleted updated -> {total}")
            return True
    except Exception as exc:
        print(f"[WARN] THM modal room count skipped safely: {exc}")
    return False


def sync_browser_profiles(labs: dict) -> bool:
    """Use Playwright headless Chromium (when available in CI) to read public pages."""
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("[INFO] Playwright not installed; skipping headless profile checks.")
        return False

    changed = False
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            user_agent="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36",
            viewport={"width": 1280, "height": 900},
        )
        page = context.new_page()

        # 1. KC7 Cyber
        try:
            page.goto(KC7_PROFILE_URL, wait_until="networkidle", timeout=35000)
            page.wait_for_timeout(2500)
            kc7_text = page.inner_text("body")
            print(f"[INFO] KC7 body length: {len(kc7_text)}")
            if parse_kc7_text(kc7_text, labs.setdefault("kc7", {})):
                changed = True
            else:
                print("[INFO] KC7 Cyber: no stat changes detected.")
        except Exception as exc:
            print(f"[WARN] KC7 Cyber sync skipped safely: {exc}")

        # 2. TryHackMe
        try:
            page.goto(THM_PROFILE_URL, wait_until="networkidle", timeout=35000)
            page.wait_for_timeout(3000)
            thm_text = page.inner_text("body")
            print(f"[INFO] THM body length: {len(thm_text)}")
            thm = labs.setdefault("tryhackme", {})
            if parse_thm_text(thm_text, thm):
                changed = True
            if count_thm_completed_rooms(page, thm):
                changed = True
        except Exception as exc:
            print(f"[WARN] TryHackMe sync skipped safely: {exc}")

        browser.close()
    return changed


def main() -> int:
    today = dt.date.today().isoformat()
    labs = load_json(LABS_PATH)
    projects = load_json(PROJECTS_PATH)

    labs_changed = sync_browser_profiles(labs)
    projects_changed = sync_github_repo_count(projects)

    # Save whenever stats change OR daily heartbeat rolls over
    if labs_changed or labs.get("lastUpdated") != today:
        labs["lastUpdated"] = today
        save_json(LABS_PATH, labs)

    if projects_changed:
        save_json(PROJECTS_PATH, projects)

    print(f"[DONE] Daily sync finished ({today}). labs_changed={labs_changed}, projects_changed={projects_changed}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
