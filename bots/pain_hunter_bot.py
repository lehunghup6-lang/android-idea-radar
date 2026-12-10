"""Bot 2 (v2 Blue Ocean): Mines Unmet App Requests (r/SomebodyMakeThis, r/AppIdeas, strict r/androidapps [Request]), Automation Workarounds (r/tasker, r/automateuser, r/shortcuts), and Ask HN."""

from __future__ import annotations

import datetime
import time
from typing import Any

import requests

from config import (
    HN_SEARCH_QUERIES,
    PAIN_INTENT_PATTERNS,
    REDDIT_SUBREDDITS,
    SELF_PROMO_PHRASES,
    STRICT_REQUEST_PHRASES,
    USER_AGENT,
)

HEADERS = {"User-Agent": "python:android-webapp-idea-radar:v2.0"}


def _score_pain_text(title: str, body: str) -> tuple[int, list[str]]:
    blob = f"{title} {body}".lower()
    hits = [pat for pat in PAIN_INTENT_PATTERNS if pat in blob]
    bonus = 0
    if "?" in title:
        bonus += 10
    if any(k in blob for k in ("android", "play store", "apk", "mobile app", "offline", "tasker", "shortcut")):
        bonus += 15
    if any(k in blob for k in ("willing to pay", "would pay", "no subscription", "one-time", "doesn't exist", "why is there no")):
        bonus += 22
    return len(hits) * 8 + bonus, hits[:6]


def _is_self_promo(title: str, body: str) -> bool:
    low = f"{title} {body[:200]}".lower()
    return any(p in low for p in SELF_PROMO_PHRASES)


def _fetch_reddit_arctic_shift(subreddit: str, after_ts: int, limit: int = 35) -> tuple[bool, list[dict[str, Any]]]:
    url = "https://arctic-shift.photon-reddit.com/api/posts/search"
    params = {
        "subreddit": subreddit,
        "after": str(after_ts),
        "limit": str(limit),
        "sort": "desc",
    }
    resp = requests.get(url, params=params, headers=HEADERS, timeout=9)
    if resp.status_code == 200:
        data = resp.json().get("data")
        if isinstance(data, list):
            return True, data
    return False, []


def _fetch_reddit_pullpush(subreddit: str, after_ts: int, limit: int = 25) -> list[dict[str, Any]]:
    url = "https://api.pullpush.io/reddit/search/submission/"
    params = {
        "subreddit": subreddit,
        "after": str(after_ts),
        "size": str(limit),
    }
    resp = requests.get(url, params=params, headers=HEADERS, timeout=6)
    if resp.status_code == 200:
        data = resp.json().get("data")
        if isinstance(data, list):
            return data
    return []


def scan_reddit_blue_ocean(days_back: int = 14, max_per_sub: int = 5) -> list[dict[str, Any]]:
    signals: list[dict[str, Any]] = []
    after_ts = int(
        (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=days_back)).timestamp()
    )

    for sub, default_platform, strict_request_only in REDDIT_SUBREDDITS:
        ok = False
        posts: list[dict[str, Any]] = []
        try:
            ok, posts = _fetch_reddit_arctic_shift(sub, after_ts=after_ts, limit=35)
        except Exception as e:
            print(f"[pain_hunter_bot] Arctic Shift r/{sub} error: {e}")

        if not ok:
            try:
                posts = _fetch_reddit_pullpush(sub, after_ts=after_ts, limit=25)
            except Exception as e:
                print(f"[pain_hunter_bot] Pullpush fallback r/{sub} error: {e}")

        time.sleep(0.95)

        ranked: list[tuple[float, dict[str, Any]]] = []
        for p in posts:
            title = (p.get("title") or "").strip()
            body = (p.get("selftext") or "").strip()
            if not title or body in ("[removed]", "[deleted]"):
                continue

            # Drop self-promotion posts ("I built X") so we hunt MISSING apps, not clones of yesterday's launch!
            if _is_self_promo(title, body):
                continue

            low_blob = f"{title} {body}".lower()
            if strict_request_only:
                if not any(req in low_blob for req in STRICT_REQUEST_PHRASES):
                    continue

            pain_score, matched = _score_pain_text(title, body)
            upvotes = int(p.get("score") or 0)
            comments = int(p.get("num_comments") or 0)

            is_pure_idea_sub = sub in ("somebodymakethis", "appideas")
            is_automation_sub = sub in ("tasker", "automateuser", "shortcuts")

            if not (is_pure_idea_sub or strict_request_only) and pain_score < 14 and upvotes < 5:
                continue

            if is_automation_sub:
                sig_type = "reddit_automation_hack"
                angle_note = (
                    f"Người dùng trên r/{sub} đang phải tự viết macro/script phức tạp vì CHƯA CÓ APP RIÊNG "
                    "đóng gói sẵn cho nhu cầu này → Rất tiềm năng biến thành 1 app Android 1-chạm!"
                )
            else:
                sig_type = "reddit_missing_app_request"
                angle_note = (
                    f"Người dùng trên r/{sub} đang trực tiếp hỏi tìm hoặc yêu cầu tạo app cho nhu cầu chưa được đáp ứng."
                )

            engagement = min(100.0, 56.0 + pain_score + min(24.0, upvotes * 0.5 + comments * 1.0))
            permalink = p.get("permalink") or ""
            url = f"https://www.reddit.com{permalink}" if permalink.startswith("/") else (p.get("url") or "")

            platform = default_platform
            if sub == "shortcuts":
                platform = "iOS->Android Port"
            elif "android" in low_blob or sub in ("androidapps", "tasker", "automateuser"):
                platform = "Android"
            elif any(w in low_blob for w in ("webapp", "web app", "saas", "browser", "extension", "self-hosted")):
                platform = "Android + Web" if "mobile" in low_blob or "app" in low_blob else "WebApp"

            ranked.append(
                (
                    engagement,
                    {
                        "source_bot": "pain_hunter_bot",
                        "source_name": f"Reddit r/{sub}",
                        "signal_type": sig_type,
                        "market": "US",
                        "platform_hint": platform,
                        "title": f"[r/{sub}] {title}",
                        "summary": (
                            f"{angle_note} ({upvotes} pts, {comments} bình luận). "
                            f"Tín hiệu: {', '.join(matched) or 'direct request'}. "
                            f"Nội dung gốc: {(body or title)[:1200]}"
                        ),
                        "url": url,
                        "engagement_score": round(engagement, 1),
                        "metadata": {
                            "subreddit": sub,
                            "upvotes": upvotes,
                            "comments": comments,
                            "matched_signals": matched,
                        },
                    },
                )
            )

        ranked.sort(key=lambda x: x[0], reverse=True)
        for _, sig in ranked[:max_per_sub]:
            signals.append(sig)

    return signals


def scan_hacker_news(days_back: int = 18) -> list[dict[str, Any]]:
    """Query Hacker News Algolia API for Ask HN unmet tool wishes and Show HN offline/niche utilities."""
    signals: list[dict[str, Any]] = []
    after_ts = int(
        (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=days_back)).timestamp()
    )
    seen_ids: set[str] = set()

    for label, q_part in HN_SEARCH_QUERIES:
        url = (
            f"https://hn.algolia.com/api/v1/search?{q_part}"
            f"&numericFilters=created_at_i>{after_ts},points>8&hitsPerPage=12"
        )
        try:
            resp = requests.get(url, headers={"User-Agent": USER_AGENT}, timeout=10)
            resp.raise_for_status()
            hits = resp.json().get("hits", [])
        except Exception as e:
            print(f"[pain_hunter_bot] HN '{label}' error: {e}")
            continue

        for h in hits[:5]:
            oid = str(h.get("objectID") or "")
            if not oid or oid in seen_ids:
                continue
            seen_ids.add(oid)
            title = (h.get("title") or "").strip()
            story_text = (h.get("story_text") or "").strip()
            points = int(h.get("points") or 0)
            comments = int(h.get("num_comments") or 0)
            hn_url = f"https://news.ycombinator.com/item?id={oid}"
            ext_url = h.get("url") or hn_url

            low = f"{title} {story_text}".lower()
            platform = "Android" if any(k in low for k in ("android", "mobile", "offline", "apk")) else "WebApp"
            if "local-first" in low or "self-hosted" in low or "pwa" in low:
                platform = "Android + Web"

            engagement = min(98.0, 58.0 + min(28.0, points * 0.25) + min(14.0, comments * 0.25))
            signals.append(
                {
                    "source_bot": "pain_hunter_bot",
                    "source_name": f"Hacker News ({label})",
                    "signal_type": "hn_ask_show",
                    "market": "US",
                    "platform_hint": platform,
                    "title": f"[HN {points}▲] {title}",
                    "summary": (
                        f"{label} — {points} điểm, {comments} bình luận. Link gốc: {ext_url}. "
                        f"Mô tả: {story_text[:900] if story_text else title}"
                    ),
                    "url": hn_url,
                    "engagement_score": round(engagement, 1),
                    "metadata": {
                        "points": points,
                        "comments": comments,
                        "external_url": ext_url,
                    },
                }
            )
    return signals


def run(full: bool = False) -> list[dict[str, Any]]:
    print("-> [Bot 2 v2: pain_hunter_bot] Mining Missing-App Requests & Automation Workarounds (Reddit + HN)...")
    signals: list[dict[str, Any]] = []
    signals.extend(scan_reddit_blue_ocean(days_back=21 if full else 14, max_per_sub=6 if full else 4))
    signals.extend(scan_hacker_news(days_back=25 if full else 18))
    print(f"   [pain_hunter_bot] Collected {len(signals)} zero-to-one pain/request signals.")
    return signals
