"""Zero-API-key daily tracker for KC7 Cyber, TryHackMe, and GitHub.

Runs automatically via GitHub Actions (no secrets or API keys needed).
Key reliability improvements:
- Uses domcontentloaded + explicit text-ready waits instead of hanging networkidle.
- Never silently fakes success: writes a clear Markdown report to $GITHUB_STEP_SUMMARY
  and emits ::warning:: annotations if KC7 or TryHackMe blocks or times out.
- Only updates lastUpdated when at least one live lab profile actually loaded.
"""

from __future__ import annotations

import datetime as dt
import json
import os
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


def looks_blocked(text: str) -> bool:
    t = text.lower()
    return (
        "just a moment" in t
        or "checking your browser" in t
        or "verify you are human" in t
        or "attention required" in t
        or "cf-browser-verification" in t
    )


def warn(msg: str) -> None:
    print(f"::warning::{msg}")


def write_summary(rows: list[tuple[str, str, str]]) -> None:
    summary_path = os.getenv("GITHUB_STEP_SUMMARY")
    lines = [
        "### Daily Portfolio Sync Report",
        "",
        "| Source | Status | Details |",
        "| :--- | :--- | :--- |",
    ]
    for source, status, details in rows:
        safe_details = details.replace("|", "\\|").replace("\n", " ")
        lines.append(f"| {source} | **{status}** | {safe_details} |")
    md = "\n".join(lines) + "\n"
    print("\n" + md)
    if summary_path:
        with open(summary_path, "a", encoding="utf-8") as f:
            f.write(md)


def sync_github_repo_count(projects: dict) -> tuple[bool, str, str]:
    headers = {
        "User-Agent": "sanskar-soc-portfolio-daily-sync/1.2",
        "Accept": "application/vnd.github+json",
    }
    token = os.getenv("GITHUB_TOKEN", "").strip()
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(GITHUB_USER_URL, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            user = json.loads(resp.read().decode("utf-8"))
        count = user.get("public_repos")
        if isinstance(count, int) and count > 0:
            if projects.get("githubRepoCount") != count:
                projects["githubRepoCount"] = count
                return True, "UPDATED", f"public_repos -> {count}"
            return False, "OK (unchanged)", f"public_repos = {count}"
        return False, "WARN", "public_repos missing in response"
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        warn(f"GitHub sync failed: {exc}")
        return False, "ERROR", str(exc)


def parse_kc7_overview(text: str, kc7: dict) -> tuple[bool, list[str]]:
    changed = False
    updates: list[str] = []

    def set_if_changed(key: str, val) -> None:
        nonlocal changed
        if kc7.get(key) != val:
            kc7[key] = val
            changed = True
            updates.append(f"{key}={val}")

    xp_match = re.search(r"XP\s+to\s+level\s+(\d+)", text, re.IGNORECASE)
    if xp_match:
        set_if_changed("level", max(1, int(xp_match.group(1)) - 1))
    else:
        lvl_match = re.search(r"(?:^|\n)\s*(\d+)\s*\n\s*Zero-two02", text, re.IGNORECASE)
        if lvl_match:
            set_if_changed("level", int(lvl_match.group(1)))

    title_match = re.search(r"Zero-two02\s*\n\s*([^,\n]+),\s*joined", text, re.IGNORECASE)
    if title_match:
        set_if_changed("title", title_match.group(1).strip())

    rank_match = re.search(r"Global\s+rank\s*\n?\s*#([\d,]+)", text, re.IGNORECASE)
    if rank_match:
        set_if_changed("globalRank", f"#{rank_match.group(1)}")

    pts_match = re.search(r"(?:^|\n)\s*Points\s*\n?\s*([\d,]+)", text, re.IGNORECASE)
    if pts_match:
        set_if_changed("points", pts_match.group(1))

    # Prefer Longest streak for portfolio display when available
    long_streak_match = re.search(r"Longest\s+(\d+)\s*days?", text, re.IGNORECASE)
    if long_streak_match:
        set_if_changed("streakDays", int(long_streak_match.group(1)))
    else:
        streak_match = re.search(r"(?:^|\n)\s*Streak\s*\n?\s*(\d+)\s*days?", text, re.IGNORECASE)
        if streak_match:
            set_if_changed("streakDays", int(streak_match.group(1)))

    q_match = re.search(r"([\d,]+)\s+questions?\s+solved", text, re.IGNORECASE)
    if q_match:
        set_if_changed("questionsSolved", int(q_match.group(1).replace(",", "")))

    b_match = re.search(r"(?:^|\n)\s*Badges\s*\n\s*(\d+)|Badges\s*\((\d+)\)", text, re.IGNORECASE)
    if b_match:
        set_if_changed("badges", int(b_match.group(1) or b_match.group(2)))

    h_match = re.search(r"([\d.]+)\s+hours?\s+of\s+play", text, re.IGNORECASE)
    if h_match:
        set_if_changed("hoursPlayed", h_match.group(1))

    g_match = re.search(r"(?:^|\n)\s*Games\s*\n?\s*(\d+)", text, re.IGNORECASE)
    if g_match:
        set_if_changed("gamesTotal", int(g_match.group(1)))

    cp_match = re.search(r"Security\s+Analyst\s+I\s*\n?\s*(\d+)\s+of\s+(\d+)\s+modules", text, re.IGNORECASE)
    if cp_match:
        done, total = int(cp_match.group(1)), int(cp_match.group(2))
        cp = kc7.setdefault("careerPath", {"name": "Security Analyst I", "completed": done, "total": total})
        if cp.get("completed") != done or cp.get("total") != total:
            cp["completed"], cp["total"] = done, total
            changed = True
            updates.append(f"path={done}/{total}")

    return changed, updates


def parse_kc7_investigations_rows(rows_data: list[list[str]], body_text: str, kc7: dict) -> tuple[bool, list[str]]:
    """Parse exact <td> cell arrays from KC7's investigations table (immune to tab-shift bugs)."""
    changed = False
    updates: list[str] = []

    played_match = re.search(r"(\d+)\s+played,\s+[\d,]+\s+questions?\s+solved", body_text, re.IGNORECASE)
    if played_match:
        val = int(played_match.group(1))
        if kc7.get("gamesPlayed") != val:
            kc7["gamesPlayed"] = val
            changed = True
            updates.append(f"gamesPlayed={val}")

    parsed = []
    difficulties = {"beginner", "intermediate", "advanced", "challenging", "easy", "medium", "hard"}
    for cells in rows_data:
        if len(cells) < 5:
            continue
        name = re.sub(r"\s+", " ", cells[0]).split(":")[0].replace("🌎", "").strip()
        prog = re.sub(r"\s+", " ", cells[2]).strip()
        pts = re.sub(r"\s+", " ", cells[3]).strip()
        rank = re.sub(r"\s+", " ", cells[4]).strip()
        # Sanity guard: never allow a Difficulty label or blank/zero-progress row to overwrite featured list
        if not name or name.lower() in difficulties or name.lower() == "how to play kc7":
            continue
        if prog.startswith("0 of "):
            continue
        prog_short = re.sub(r"\s+of\s+", "/", prog)
        if name.upper() == "DAILY7":
            meta = f"Best Rank {rank}" if rank.startswith("#") else f"{prog_short} · {pts} pts"
            name = "DAILY7 Live Challenges"
        elif rank.startswith("#"):
            meta = f"{prog_short} · Rank {rank}"
        else:
            meta = f"{prog_short} · {pts} pts"
        parsed.append({"name": name, "meta": meta, "tone": "mono"})

    if parsed:
        daily = [r for r in parsed if r["name"].startswith("DAILY7")]
        others = [r for r in parsed if not r["name"].startswith("DAILY7")]
        featured = (others[:5] + daily[:1])[:6]
        if kc7.get("investigations") != featured:
            kc7["investigations"] = featured
            changed = True
            updates.append(f"investigations={len(featured)}")

    return changed, updates


def parse_thm_text(text: str, thm: dict) -> tuple[bool, list[str]]:
    changed = False
    updates: list[str] = []

    def set_if_changed(key: str, val) -> None:
        nonlocal changed
        if thm.get(key) != val:
            thm[key] = val
            changed = True
            updates.append(f"{key}={val}")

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

    return changed, updates


def sync_browser_profiles(labs: dict) -> tuple[bool, bool, list[tuple[str, str, str]]]:
    """Returns (any_changed, any_live_ok, report_rows)."""
    report: list[tuple[str, str, str]] = []
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        warn("Playwright not installed; skipping KC7 & TryHackMe live checks.")
        return False, False, [
            ("KC7 Cyber", "SKIPPED", "Playwright not installed"),
            ("TryHackMe", "SKIPPED", "Playwright not installed"),
        ]

    changed = False
    any_ok = False
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=True,
            args=["--disable-blink-features=AutomationControlled", "--no-sandbox"],
        )
        context = browser.new_context(
            user_agent="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
            viewport={"width": 1280, "height": 900},
            locale="en-US",
        )
        page = context.new_page()

        # 1. KC7 Cyber
        kc7 = labs.setdefault("kc7", {})
        kc7_updates: list[str] = []
        try:
            page.goto(KC7_PROFILE_URL, wait_until="domcontentloaded", timeout=35000)
            page.wait_for_function(
                "() => document.body && /global\\s+rank/i.test(document.body.innerText)",
                timeout=25000,
            )
            page.wait_for_timeout(1200)
            kc7_overview = page.inner_text("body")
            if looks_blocked(kc7_overview):
                warn("KC7 Cyber returned a bot/Cloudflare challenge page on GitHub runner.")
                report.append(("KC7 Cyber", "BLOCKED", "Bot/challenge page on runner IP"))
            else:
                any_ok = True
                c1, u1 = parse_kc7_overview(kc7_overview, kc7)
                if c1:
                    changed = True
                    kc7_updates.extend(u1)

                # Investigations tab (read real <td> cells directly — no tab-split shifting)
                try:
                    page.goto(KC7_INVESTIGATIONS_URL, wait_until="domcontentloaded", timeout=35000)
                    page.wait_for_function(
                        "() => document.querySelectorAll('table tbody tr').length > 0",
                        timeout=20000,
                    )
                    page.wait_for_timeout(1000)
                    rows_data = page.eval_on_selector_all(
                        "table tbody tr",
                        "trs => trs.map(tr => Array.from(tr.querySelectorAll('td')).map(td => (td.innerText || td.textContent || '').trim()))",
                    )
                    c2, u2 = parse_kc7_investigations_rows(rows_data, page.inner_text("body"), kc7)
                    if c2:
                        changed = True
                        kc7_updates.extend(u2)
                except Exception as exc:
                    warn(f"KC7 investigations tab skipped: {exc}")

                if kc7_updates:
                    report.append(("KC7 Cyber", "UPDATED", ", ".join(kc7_updates)))
                else:
                    report.append(("KC7 Cyber", "OK (unchanged)", f"{kc7.get('globalRank')} · {kc7.get('points')} pts · {kc7.get('questionsSolved')} solved"))
        except Exception as exc:
            sample = ""
            try:
                sample = page.inner_text("body")[:140].replace("\n", " ")
            except Exception:
                pass
            status = "BLOCKED" if looks_blocked(sample) else "TIMEOUT/ERROR"
            warn(f"KC7 Cyber {status}: {exc} | sample={sample!r}")
            report.append(("KC7 Cyber", status, f"{type(exc).__name__}: {sample or str(exc)[:120]}"))

        # 2. TryHackMe
        thm = labs.setdefault("tryhackme", {})
        thm_updates: list[str] = []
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
            page.goto(THM_PROFILE_URL, wait_until="domcontentloaded", timeout=35000)
            page.wait_for_function(
                "() => document.body && /highest\\s*streak/i.test(document.body.innerText)",
                timeout=25000,
            )
            page.wait_for_timeout(1500)
            thm_text = page.inner_text("body")
            if looks_blocked(thm_text):
                warn("TryHackMe returned a bot/Cloudflare challenge page on GitHub runner.")
                report.append(("TryHackMe", "BLOCKED", "Bot/challenge page on runner IP"))
            else:
                any_ok = True
                c1, u1 = parse_thm_text(thm_text, thm)
                if c1:
                    changed = True
                    thm_updates.extend(u1)

                try:
                    rank_btn = page.locator("button[aria-label^='0x']").first
                    if rank_btn.count() > 0:
                        label = (rank_btn.get_attribute("aria-label") or "").strip()
                        if label and thm.get("rankTitle") != label:
                            thm["rankTitle"] = label
                            changed = True
                            thm_updates.append(f"rankTitle={label}")
                except Exception:
                    pass

                # Open "Show all" rooms modal to count rooms
                try:
                    show_all = page.locator("button:has-text('Show all')").last
                    if show_all.count() > 0:
                        show_all.scroll_into_view_if_needed()
                        show_all.click(timeout=10000)
                        page.wait_for_timeout(2000)
                except Exception:
                    pass

                if captured_room_count is not None:
                    if thm.get("roomsCompleted") != captured_room_count:
                        thm["roomsCompleted"] = captured_room_count
                        changed = True
                        thm_updates.append(f"roomsCompleted={captured_room_count}")
                else:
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
                        if seen_hrefs and thm.get("roomsCompleted") != len(seen_hrefs):
                            thm["roomsCompleted"] = len(seen_hrefs)
                            changed = True
                            thm_updates.append(f"roomsCompleted={len(seen_hrefs)}")
                    except Exception:
                        pass

                if thm_updates:
                    report.append(("TryHackMe", "UPDATED", ", ".join(thm_updates)))
                else:
                    report.append(("TryHackMe", "OK (unchanged)", f"{thm.get('rankTitle')} · {thm.get('roomsCompleted')} rooms · {thm.get('yearlyEvents')} events"))
        except Exception as exc:
            sample = ""
            try:
                sample = page.inner_text("body")[:140].replace("\n", " ")
            except Exception:
                pass
            status = "BLOCKED" if looks_blocked(sample) else "TIMEOUT/ERROR"
            warn(f"TryHackMe {status}: {exc} | sample={sample!r}")
            report.append(("TryHackMe", status, f"{type(exc).__name__}: {sample or str(exc)[:120]}"))

        browser.close()
    return changed, any_ok, report


def main() -> int:
    today = dt.date.today().isoformat()
    labs = load_json(LABS_PATH)
    projects = load_json(PROJECTS_PATH)

    labs_changed, any_lab_ok, lab_report = sync_browser_profiles(labs)
    projects_changed, gh_status, gh_details = sync_github_repo_count(projects)

    # Only update lastUpdated when at least one live lab profile actually loaded!
    if labs_changed or (any_lab_ok and labs.get("lastUpdated") != today):
        labs["lastUpdated"] = today
        save_json(LABS_PATH, labs)

    if projects_changed:
        save_json(PROJECTS_PATH, projects)

    write_summary(lab_report + [("GitHub Repos", gh_status, gh_details)])
    return 0


if __name__ == "__main__":
    sys.exit(main())
