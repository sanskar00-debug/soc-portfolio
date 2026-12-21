"""Zero-API-key daily tracker for KC7 Cyber, TryHackMe, and GitHub.

Runs automatically via GitHub Actions (no secrets or API keys needed).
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
KC7_INVESTIGATIONS_URL = "https://kc7cyber.com/profile/Zero-two02?tab=investigations"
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


def parse_kc7_overview(text: str, kc7: dict) -> bool:
    """Parse KC7 Cyber Overview innerText matching its exact label-over-value layout.

    Real KC7 innerText examples:
      "646 of 4,511 XP to level 21"
      "Global rank\n#4,024"
      "Points\n9,671"
      "Streak\n8 days"
      "310 questions solved"
      "Badges\n11"   /   "Badges (11)"
      "18.5 hours of play"
      "Security Analyst I\n7 of 7 modules, complete"
    """
    changed = False

    def set_if_changed(key: str, val) -> None:
        nonlocal changed
        if kc7.get(key) != val:
            kc7[key] = val
            changed = True
            print(f"[OK] KC7 {key} updated -> {val}")

    # Level from "XP to level 21" (current level = next - 1) OR fallback "^\s*(\d+)\s*\nZero-two02"
    xp_match = re.search(r"XP\s+to\s+level\s+(\d+)", text, re.IGNORECASE)
    if xp_match:
        set_if_changed("level", max(1, int(xp_match.group(1)) - 1))
    else:
        lvl_match = re.search(r"(?:^|\n)\s*(\d+)\s*\n\s*Zero-two02", text, re.IGNORECASE)
        if lvl_match:
            set_if_changed("level", int(lvl_match.group(1)))

    # Global rank
    rank_match = re.search(r"Global\s+rank\s*\n?\s*#([\d,]+)", text, re.IGNORECASE)
    if rank_match:
        set_if_changed("globalRank", f"#{rank_match.group(1)}")

    # Total points
    pts_match = re.search(r"(?:^|\n)\s*Points\s*\n?\s*([\d,]+)", text, re.IGNORECASE)
    if pts_match:
        set_if_changed("points", pts_match.group(1))

    # Streak days
    streak_match = re.search(r"(?:^|\n)\s*Streak\s*\n?\s*(\d+)\s*days?", text, re.IGNORECASE)
    if streak_match:
        set_if_changed("streakDays", int(streak_match.group(1)))

    # Questions solved
    q_match = re.search(r"([\d,]+)\s+questions?\s+solved", text, re.IGNORECASE)
    if q_match:
        set_if_changed("questionsSolved", int(q_match.group(1).replace(",", "")))

    # Badges count ("Badges\n11" or "Badges (11)")
    b_match = re.search(r"(?:^|\n)\s*Badges\s*\n\s*(\d+)|Badges\s*\((\d+)\)", text, re.IGNORECASE)
    if b_match:
        set_if_changed("badges", int(b_match.group(1) or b_match.group(2)))

    # Hours played ("18.5 hours of play")
    h_match = re.search(r"([\d.]+)\s+hours?\s+of\s+play", text, re.IGNORECASE)
    if h_match:
        set_if_changed("hoursPlayed", h_match.group(1))

    # Games played count
    g_match = re.search(r"(?:^|\n)\s*Games\s*\n?\s*(\d+)", text, re.IGNORECASE)
    if g_match:
        set_if_changed("gamesTotal", int(g_match.group(1)))

    # Career path progress
    cp_match = re.search(r"Career\s+paths?\s*\n?\s*([^\n]+)\s*\n\s*(\d+)\s+of\s+(\d+)\s+modules", text, re.IGNORECASE)
    if cp_match:
        name = cp_match.group(1).strip()
        done, total = int(cp_match.group(2)), int(cp_match.group(3))
        cp = kc7.setdefault("careerPath", {"name": name, "completed": done, "total": total})
        if cp.get("name") != name or cp.get("completed") != done or cp.get("total") != total:
            cp["name"], cp["completed"], cp["total"] = name, done, total
            changed = True
            print(f"[OK] KC7 careerPath updated -> {name} {done}/{total}")

    return changed


def parse_kc7_investigations(text: str, kc7: dict) -> bool:
    """Parse KC7 Investigations tab table into the featured investigations list."""
    changed = False

    played_match = re.search(r"(\d+)\s+played,\s+[\d,]+\s+questions?\s+solved", text, re.IGNORECASE)
    if played_match:
        val = int(played_match.group(1))
        if kc7.get("gamesPlayed") != val:
            kc7["gamesPlayed"] = val
            changed = True
            print(f"[OK] KC7 gamesPlayed updated -> {val}")

    rows = []
    for line in text.splitlines():
        parts = [p.strip() for p in line.split("\t") if p.strip()]
        if len(parts) < 5 or parts[0].lower() == "investigation":
            continue
        name, _diff, prog, pts, rank = parts[0], parts[1], parts[2], parts[3], parts[4]
        clean_name = name.split(":")[0].replace("🌎", "").strip()
        if clean_name.lower() == "how to play kc7":
            continue
        prog_short = re.sub(r"\s+of\s+", "/", prog)
        if clean_name.upper() == "DAILY7":
            meta = f"Best Rank {rank}"
            clean_name = "DAILY7 Live Challenges"
        elif rank and rank.startswith("#"):
            meta = f"{prog_short} · Rank {rank}"
        else:
            meta = f"{prog_short} · {pts} pts"
        rows.append({"name": clean_name, "meta": meta, "tone": "mono"})

    # Keep top 6 most impressive/recent investigations (put DAILY7 at the bottom)
    if rows:
        daily = [r for r in rows if r["name"].startswith("DAILY7")]
        others = [r for r in rows if not r["name"].startswith("DAILY7")]
        featured = (others[:5] + daily[:1])[:6]
        if kc7.get("investigations") != featured:
            kc7["investigations"] = featured
            changed = True
            print(f"[OK] KC7 investigations list updated ({len(featured)} items)")

    return changed


def parse_thm_text(text: str, thm: dict) -> bool:
    """Parse TryHackMe innerText matching its concatenated number-before-label layout.

    Real TryHackMe innerText examples:
      "Top 30%Ranking"
      "9Highest streak"
      "SilverHighest league"
      "223 events in the last year"
    """
    changed = False

    def set_if_changed(key: str, val) -> None:
        nonlocal changed
        if thm.get(key) != val:
            thm[key] = val
            changed = True
            print(f"[OK] THM {key} updated -> {val}")

    top_match = re.search(r"(Top\s+\d+%)(?:\s*Ranking)?", text, re.IGNORECASE)
    if top_match:
        set_if_changed("ranking", top_match.group(1).title())

    streak_match = re.search(
        r"(\d+)\s*(?:days?\s*)?Highest\s*streak|Highest\s*streak\s*[:\-]?\s*(\d+)",
        text,
        re.IGNORECASE,
    )
    if streak_match:
        val = int(streak_match.group(1) or streak_match.group(2))
        if val > 0:
            set_if_changed("bestStreakDays", val)

    events_match = re.search(r"([\d,]+)\s+events\s+in\s+the\s+last\s+year", text, re.IGNORECASE)
    if events_match:
        val = int(events_match.group(1).replace(",", ""))
        if val > 0:
            set_if_changed("yearlyEvents", val)

    league_match = re.search(r"(Bronze|Silver|Gold|Platinum|Diamond|Sapphire|Ruby|Onyx)\s*Highest\s*league", text, re.IGNORECASE)
    if league_match:
        set_if_changed("league", f"{league_match.group(1).title()} League")

    return changed


def sync_browser_profiles(labs: dict) -> bool:
    """Use Playwright headless Chromium (in CI) to read public KC7 & TryHackMe profiles."""
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("[INFO] Playwright not installed; skipping headless profile checks.")
        return False

    changed = False
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            user_agent="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
            viewport={"width": 1280, "height": 900},
        )
        page = context.new_page()

        # 1. KC7 Cyber Overview
        kc7 = labs.setdefault("kc7", {})
        try:
            page.goto(KC7_PROFILE_URL, wait_until="networkidle", timeout=40000)
            page.wait_for_timeout(3000)
            kc7_overview = page.inner_text("body")
            print(f"[INFO] KC7 overview length={len(kc7_overview)} | sample={kc7_overview[:160]!r}")
            if parse_kc7_overview(kc7_overview, kc7):
                changed = True
        except Exception as exc:
            print(f"[WARN] KC7 overview sync skipped safely: {exc}")

        # 2. KC7 Cyber Investigations tab
        try:
            page.goto(KC7_INVESTIGATIONS_URL, wait_until="networkidle", timeout=40000)
            page.wait_for_timeout(2500)
            kc7_inv = page.inner_text("body")
            print(f"[INFO] KC7 investigations length={len(kc7_inv)}")
            if parse_kc7_investigations(kc7_inv, kc7):
                changed = True
        except Exception as exc:
            print(f"[WARN] KC7 investigations sync skipped safely: {exc}")

        # 3. TryHackMe (capture API totalDocs from network response + DOM fallback)
        thm = labs.setdefault("tryhackme", {})
        captured_room_count: int | None = None

        def on_response(resp) -> None:
            nonlocal captured_room_count
            if "completed-rooms" in resp.url and resp.status == 200:
                try:
                    data = resp.json()
                    total_docs = data.get("data", {}).get("totalDocs")
                    if total_docs is None:
                        total_docs = data.get("totalDocs")
                    if isinstance(total_docs, int) and total_docs > 0:
                        captured_room_count = total_docs
                except Exception:
                    pass

        page.on("response", on_response)
        try:
            page.goto(THM_PROFILE_URL, wait_until="networkidle", timeout=40000)
            page.wait_for_timeout(3500)
            thm_text = page.inner_text("body")
            print(f"[INFO] THM body length={len(thm_text)} | sample={thm_text[:160]!r}")
            if parse_thm_text(thm_text, thm):
                changed = True

            # Rank title is exposed via aria-label (not innerText)
            try:
                rank_btn = page.locator("button[aria-label^='0x']").first
                if rank_btn.count() > 0:
                    label = (rank_btn.get_attribute("aria-label") or "").strip()
                    if label and thm.get("rankTitle") != label:
                        thm["rankTitle"] = label
                        changed = True
                        print(f"[OK] THM rankTitle updated -> {label}")
            except Exception as exc:
                print(f"[WARN] THM rankTitle aria-label skipped: {exc}")

            # Open "Show all" rooms modal to trigger completed-rooms network response & count rooms
            try:
                show_all = page.locator("button:has-text('Show all')").last
                if show_all.count() > 0:
                    show_all.scroll_into_view_if_needed()
                    show_all.click(timeout=10000)
                    page.wait_for_timeout(2000)
            except Exception as exc:
                print(f"[WARN] THM 'Show all' click skipped: {exc}")

            if captured_room_count is not None:
                print(f"[INFO] THM API totalDocs={captured_room_count}")
                if thm.get("roomsCompleted") != captured_room_count:
                    thm["roomsCompleted"] = captured_room_count
                    changed = True
                    print(f"[OK] THM roomsCompleted updated -> {captured_room_count}")
            else:
                # Fallback: paginate modal links
                try:
                    seen_hrefs: set[str] = set()
                    for page_idx in range(1, 25):
                        dialog = page.locator("[role='dialog']").first
                        if dialog.count() == 0:
                            break
                        hrefs = dialog.eval_on_selector_all(
                            "a[href*='/room/']",
                            "els => els.map(e => e.getAttribute('href') || '').filter(Boolean)",
                        )
                        before = len(seen_hrefs)
                        for h in hrefs:
                            seen_hrefs.add(h.split("?")[0].rstrip("/"))
                        next_btn = dialog.locator("button:has-text('Next')").first
                        if next_btn.count() == 0 or not next_btn.is_enabled() or (page_idx > 1 and len(seen_hrefs) == before):
                            break
                        next_btn.click(timeout=8000)
                        page.wait_for_timeout(1200)
                    if seen_hrefs:
                        total = len(seen_hrefs)
                        print(f"[INFO] THM modal fallback rooms={total}")
                        if thm.get("roomsCompleted") != total:
                            thm["roomsCompleted"] = total
                            changed = True
                            print(f"[OK] THM roomsCompleted updated -> {total}")
                except Exception as exc:
                    print(f"[WARN] THM modal fallback skipped: {exc}")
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

    if labs_changed or labs.get("lastUpdated") != today:
        labs["lastUpdated"] = today
        save_json(LABS_PATH, labs)

    if projects_changed:
        save_json(PROJECTS_PATH, projects)

    print(f"[DONE] Daily sync finished ({today}). labs_changed={labs_changed}, projects_changed={projects_changed}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
