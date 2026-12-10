"""Bot 2: PainHunterBot — Mines real user pain points & app requests from Reddit (Arctic Shift + Pullpush) and Hacker News."""

from __future__ import annotations

import datetime
import time
from typing import Any

import requests

from config import HN_SEARCH_QUERIES, PAIN_INTENT_PATTERNS, REDDIT_SUBREDDITS, USER_AGENT

HEADERS = {"User-Agent": "python:android-webapp-idea-radar:v1.0"}


def _score_pain_text(title: str, body: str) -> tuple[int, list[str]]:
    blob = f"{title} {body}".lower()
    hits = [pat for pat in PAIN_INTENT_PATTERNS if pat in blob]
    bonus = 0
    if "?" in title:
        bonus += 8
    if any(k in blob for k in ("android", "play store", "apk", "mobile app", "offline")):
        bonus += 15
    if any(k in blob for k in ("willing to pay", "would pay", "no subscription", "one-time", "alternative to")):
        bonus += 18
    return len(hits) * 8 + bonus, hits[:6]


def _fetch_reddit_arctic_shift(subreddit: str, after_ts: int, limit: int = 25) -> tuple[bool, list[dict[str, Any]]]:
    url = "https://arctic-shift.photon-reddit.com/api/posts/search"
    params = {
        "subreddit": subreddit,
        "after": str(after_ts),
        "limit": str(limit),
        "sort": "desc",
    }
    resp = requests.get(url, params=params, headers=HEADERS, timeout=8)
    if resp.status_code == 200:
        data = resp.json().get("data")
        if isinstance(data, list):
            return True, data
    return False, []


def _fetch_reddit_pullpush(subreddit: str, after_ts: int, limit: int = 20) -> list[dict[str, Any]]:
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


def scan_reddit_pain_points(days_back: int = 10, max_per_sub: int = 5) -> list[dict[str, Any]]:
    signals: list[dict[str, Any]] = []
    after_ts = int(
        (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=days_back)).timestamp()
    )

    for sub, default_platform in REDDIT_SUBREDDITS:
        ok = False
        posts: list[dict[str, Any]] = []
        try:
            ok, posts = _fetch_reddit_arctic_shift(sub, after_ts=after_ts, limit=30)
        except Exception as e:
            print(f"[pain_hunter_bot] Arctic Shift r/{sub} error: {e}")

        if not ok:
            try:
                posts = _fetch_reddit_pullpush(sub, after_ts=after_ts, limit=25)
            except Exception as e:
                print(f"[pain_hunter_bot] Pullpush fallback r/{sub} error: {e}")

        # Polite delay to avoid Arctic Shift 422 throttling
        time.sleep(0.9)

        ranked: list[tuple[float, dict[str, Any]]] = []
        for p in posts:
            title = (p.get("title") or "").strip()
            body = (p.get("selftext") or "").strip()
            if not title or body in ("[removed]", "[deleted]"):
                continue

            pain_score, matched = _score_pain_text(title, body)
            upvotes = int(p.get("score") or 0)
            comments = int(p.get("num_comments") or 0)

            # In pure idea/request subreddits, almost every non-removed post is relevant
            is_idea_sub = sub in ("androidapps", "somebodymakethis", "appideas")
            if not is_idea_sub and pain_score < 14 and upvotes < 10:
                continue

            engagement = min(100.0, 50.0 + pain_score + min(25.0, upvotes * 0.4 + comments * 0.8))
            permalink = p.get("permalink") or ""
            url = f"https://www.reddit.com{permalink}" if permalink.startswith("/") else (p.get("url") or "")

            low_blob = f"{title} {body}".lower()
            platform = default_platform
            if "android" in low_blob or sub == "androidapps":
                platform = "Android"
            elif any(w in low_blob for w in ("webapp", "web app", "saas", "browser", "extension")):
                platform = "WebApp" if default_platform == "Web" else "Android + Web"

            ranked.append(
                (
                    engagement,
                    {
                        "source_bot": "pain_hunter_bot",
                        "source_name": f"Reddit r/{sub}",
                        "signal_type": "reddit_pain_request",
                        "market": "US",
                        "platform_hint": platform,
                        "title": f"[r/{sub}] {title}",
                        "summary": (
                            f"Subreddit r/{sub} ({upvotes} pts, {comments} bình luận). "
                            f"Tín hiệu khớp: {', '.join(matched) or 'idea thread'}. "
                            f"Nội dung: {(body or title)[:1200]}"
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


def scan_hacker_news(days_back: int = 14) -> list[dict[str, Any]]:
    """Query Hacker News Algolia API for Ask HN pain requests and Show HN Android/Web launches."""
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

        for h in hits[:6]:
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
            if "local-first" in low or "pwa" in low:
                platform = "Android + Web"

            engagement = min(98.0, 55.0 + min(30.0, points * 0.25) + min(15.0, comments * 0.25))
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
    print("-> [Bot 2: pain_hunter_bot] Mining Reddit pain/request threads & Hacker News...")
    signals: list[dict[str, Any]] = []
    signals.extend(scan_reddit_pain_points(days_back=14 if full else 10, max_per_sub=6 if full else 4))
    signals.extend(scan_hacker_news(days_back=21 if full else 14))
    print(f"   [pain_hunter_bot] Collected {len(signals)} raw signals.")
    return signals
