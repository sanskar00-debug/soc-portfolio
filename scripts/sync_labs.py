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
    """Extract key public stats from rendered TryHackMe profile text."""
    changed = False
    top_match = re.search(r"(Top\s+\d+%)", text, re.IGNORECASE)
    if top_match:
        val = top_match.group(1).title()
        if thm.get("ranking") != val:
            thm["ranking"] = val
            changed = True
            print(f"[OK] THM ranking updated -> {val}")

    rooms_match = re.search(r"(\d+)\s*completed\s*rooms|completed\s*rooms?\s*[:\-]?\s*(\d+)", text, re.IGNORECASE)
    if rooms_match:
        val = int(rooms_match.group(1) or rooms_match.group(2))
        if val > 0 and thm.get("roomsCompleted") != val:
            thm["roomsCompleted"] = val
            changed = True
            print(f"[OK] THM roomsCompleted updated -> {val}")

    streak_match = re.search(r"(\d+)\s*days?\s*(?:highest\s*)?streak|highest\s*streak\s*[:\-]?\s*(\d+)", text, re.IGNORECASE)
    if streak_match:
        val = int(streak_match.group(1) or streak_match.group(2))
        if val > 0 and thm.get("bestStreakDays") != val:
            thm["bestStreakDays"] = val
            changed = True
            print(f"[OK] THM bestStreakDays updated -> {val}")

    return changed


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
            user_agent="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36"
        )
        page = context.new_page()

        for label, url, parser, section in (
            ("KC7 Cyber", KC7_PROFILE_URL, parse_kc7_text, labs.setdefault("kc7", {})),
            ("TryHackMe", THM_PROFILE_URL, parse_thm_text, labs.setdefault("tryhackme", {})),
        ):
            try:
                page.goto(url, wait_until="networkidle", timeout=35000)
                page.wait_for_timeout(2500)
                body_text = page.inner_text("body")
                if parser(body_text, section):
                    changed = True
                else:
                    print(f"[INFO] {label}: no stat changes detected.")
            except Exception as exc:
                print(f"[WARN] {label} sync skipped safely: {exc}")

        browser.close()
    return changed


def main() -> int:
    today = dt.date.today().isoformat()
    labs = load_json(LABS_PATH)
    projects = load_json(PROJECTS_PATH)

    labs_changed = sync_browser_profiles(labs)
    projects_changed = sync_github_repo_count(projects)

    # Refresh lastUpdated whenever a sync completes cleanly (keeps daily heartbeat accurate)
    if labs_changed or labs.get("lastUpdated") != today:
        labs["lastUpdated"] = today
        save_json(LABS_PATH, labs)

    if projects_changed:
        save_json(PROJECTS_PATH, projects)

    print(f"[DONE] Daily sync finished ({today}). labs_changed={labs_changed}, projects_changed={projects_changed}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
