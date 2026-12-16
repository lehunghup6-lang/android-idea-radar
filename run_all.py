"""Main CLI orchestrator for the Android & WebApp Idea Hunter Bot Suite."""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path
from typing import Any

import requests

from analyst import analyze_signals
from bots import demand_radar_bot, launch_wrapper_bot, pain_hunter_bot, store_clone_bot, web_ext_bot
from dashboard_builder import build_dashboard, build_markdown_report
from storage import IdeaStore

BOT_REGISTRY = {
    "store": store_clone_bot.run,
    "webext": web_ext_bot.run,
    "pain": pain_hunter_bot.run,
    "launch": launch_wrapper_bot.run,
    "radar": demand_radar_bot.run,
}


def send_telegram_notification(top_ideas: list[dict[str, Any]], report_path: Path) -> None:
    """Send digest via Bot API (GitHub Actions) or local Telethon Saved Messages helper."""
    if not top_ideas:
        return

    lines = ["IdeaRadar — Top Y Tuong App Android & WebApp Hom Nay:\n"]
    for idx, idea in enumerate(top_ideas[:7], start=1):
        lines.append(
            f"{idx}. [{idea['score_total']}/100 | {idea['platform']}] {idea['title']}\n"
            f"   - {idea['tagline']}\n"
            f"   - Kiem tien: {idea['monetization_model'][:110]}"
        )
    message = "\n".join(lines)[:3900]

    # Option 1: Telegram Bot API (for GitHub Actions Secrets: TELEGRAM_BOT_TOKEN + TELEGRAM_CHAT_ID)
    bot_token = os.getenv("TELEGRAM_BOT_TOKEN")
    chat_id = os.getenv("TELEGRAM_CHAT_ID")
    if bot_token and chat_id:
        try:
            resp = requests.post(
                f"https://api.telegram.org/bot{bot_token}/sendMessage",
                json={"chat_id": chat_id, "text": message, "disable_web_page_preview": True},
                timeout=12,
            )
            print(f"[telegram] Bot API status: {resp.status_code}")
            return
        except Exception as e:
            print(f"[telegram] Bot API error: {e}")

    # Option 2: Local machine Saved Messages helper (never runs in GitHub Actions)
    local_helper = Path.home() / ".gemini" / "config" / "telegram" / "send_telegram.py"
    if local_helper.exists() and os.getenv("GITHUB_ACTIONS") != "true":
        try:
            subprocess.run(
                [sys.executable, str(local_helper), "-f", str(report_path), "-m", message],
                check=False,
                timeout=30,
            )
        except Exception as e:
            print(f"[telegram] Local helper error: {e}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Android & WebApp Idea Hunter Bot Suite (4 Scraper Bots + Gemini AI Analyst + Dashboard)"
    )
    parser.add_argument(
        "--bots",
        default="all",
        help="Comma-separated bots to run: all, or subset of store,webext,pain,launch,radar (default: all)",
    )
    parser.add_argument(
        "--full",
        action="store_true",
        help="Deeper scan (more App Store checks, Play Store niches, Reddit/GitHub results)",
    )
    parser.add_argument(
        "--skip-ai",
        action="store_true",
        help="Only scrape raw signals & rebuild dashboard without calling Gemini AI",
    )
    parser.add_argument(
        "--max-signals",
        type=int,
        default=54,
        help="Maximum unanalyzed raw signals to pass to Gemini per run (default: 54)",
    )
    parser.add_argument(
        "--telegram",
        action="store_true",
        help="Send top daily digest to Telegram (Bot API env vars or local Saved Messages)",
    )
    return parser.parse_args()


def main() -> int:
    # Ensure UTF-8 console output on Windows
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass

    args = parse_args()
    selected_bots = (
        list(BOT_REGISTRY.keys())
        if args.bots.strip().lower() == "all"
        else [b.strip().lower() for b in args.bots.split(",") if b.strip().lower() in BOT_REGISTRY]
    )

    if not selected_bots:
        print("No valid bots selected. Choose from: all, store, pain, launch, radar")
        return 1

    print("=" * 68)
    print(f"IdeaRadar Bot Suite | Running bots: {', '.join(selected_bots)} | full={args.full}")
    print("=" * 68)

    store = IdeaStore()
    all_raw: list[dict[str, Any]] = []
    errors: list[str] = []

    for bot_key in selected_bots:
        try:
            items = BOT_REGISTRY[bot_key](full=args.full)
            all_raw.extend(items)
        except Exception as e:
            msg = f"{bot_key} failed: {e}"
            print(f"[ERROR] {msg}")
            errors.append(msg)

    fetched_count, new_count = store.upsert_signals(all_raw)
    print(f"\n[storage] Signals fetched: {fetched_count} | Brand-new stored: {new_count}")

    ideas_saved = 0
    if not args.skip_ai:
        pending = store.get_unanalyzed_signals(limit=args.max_signals)
        if pending:
            ideas, processed_ids = analyze_signals(
                pending,
                max_signals=args.max_signals,
                batch_size=18,
                max_ideas_per_batch=7,
            )
            ideas_saved = store.upsert_ideas(ideas)
            store.mark_signals_analyzed(processed_ids)
            print(f"[storage] Saved/updated {ideas_saved} analyzed Idea Cards.")
        else:
            print("[analyst] No new unanalyzed signals pending.")

    all_ideas = store.get_all_ideas(limit=300)
    recent_signals = store.get_recent_signals(limit=200)
    store.log_run(
        bots_run=selected_bots,
        signals_fetched=fetched_count,
        signals_new=new_count,
        ideas_created=ideas_saved,
        status="ok" if not errors else "partial",
        notes="; ".join(errors),
    )
    run_history = store.get_run_history(limit=20)
    store.close()

    report_path, latest_path = build_markdown_report(
        ideas=all_ideas,
        signals_count=fetched_count,
        new_signals_count=new_count,
    )
    dashboard_path = build_dashboard(
        ideas=all_ideas,
        recent_signals=recent_signals,
        run_history=run_history,
    )

    print("\n" + "=" * 68)
    print(f"DONE! Total ideas in hub : {len(all_ideas)}")
    print(f"Daily Markdown report    : {report_path}")
    print(f"Latest Markdown report   : {latest_path}")
    print(f"Interactive Dashboard    : {dashboard_path}")
    print("=" * 68)

    if args.telegram and all_ideas:
        send_telegram_notification(all_ideas, report_path)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
