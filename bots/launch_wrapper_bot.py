"""Bot 3: LaunchWrapperBot — Product Hunt new launches, GitHub fast-growing repos (Android/CLI-to-App wrappers), and Dev.to ShowDev."""

from __future__ import annotations

import datetime
import re
import xml.etree.ElementTree as ET
from typing import Any

import requests

from config import GITHUB_SEARCH_QUERIES, USER_AGENT, get_github_token

HEADERS = {"User-Agent": USER_AGENT}


def scan_product_hunt_feed(limit: int = 12) -> list[dict[str, Any]]:
    """Fetch fresh Product Hunt launches via official Atom RSS feed."""
    signals: list[dict[str, Any]] = []
    try:
        resp = requests.get("https://www.producthunt.com/feed", headers=HEADERS, timeout=12)
        resp.raise_for_status()
        root = ET.fromstring(resp.content)
        ns = {"atom": "http://www.w3.org/2005/Atom"}
        entries = root.findall("atom:entry", ns)
        for idx, entry in enumerate(entries[:limit], start=1):
            title = (entry.findtext("atom:title", "", ns) or "").strip()
            link_el = entry.find("atom:link", ns)
            url = link_el.attrib.get("href", "") if link_el is not None else ""
            raw_content = (entry.findtext("atom:content", "", ns) or "").strip()
            clean = re.sub(r"<[^>]+>", " ", raw_content)
            clean = re.sub(r"\s+", " ", clean).strip()
            if not title:
                continue
            low = f"{title} {clean}".lower()
            platform = (
                "Android"
                if any(k in low for k in ("android", "mobile", "phone", "ios"))
                else "Android + Web"
            )
            signals.append(
                {
                    "source_bot": "launch_wrapper_bot",
                    "source_name": "Product Hunt Daily",
                    "signal_type": "product_hunt_launch",
                    "market": "US",
                    "platform_hint": platform,
                    "title": f"[Product Hunt #{idx}] {title}",
                    "summary": (
                        f"Sản phẩm mới launch trên Product Hunt: {title}. "
                        f"Mô tả: {clean[:700]}. "
                        "Đánh giá khả năng làm bản Android gọn nhẹ / offline hoặc bản Việt hóa."
                    ),
                    "url": url,
                    "engagement_score": max(65.0, 86.0 - idx * 1.5),
                    "metadata": {"rank": idx},
                }
            )
    except Exception as e:
        print(f"[launch_wrapper_bot] Product Hunt feed error: {e}")
    return signals


def scan_github_fast_growing(days_back: int = 30) -> list[dict[str, Any]]:
    """Find fast-growing GitHub repos (Android apps, offline tools, CLI tools ripe to wrap as mobile/web apps)."""
    signals: list[dict[str, Any]] = []
    since_date = (
        datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=days_back)
    ).strftime("%Y-%m-%d")

    gh_headers = {
        "User-Agent": USER_AGENT,
        "Accept": "application/vnd.github+json",
    }
    tok = get_github_token()
    if tok:
        gh_headers["Authorization"] = f"Bearer {tok}"

    seen_repos: set[str] = set()

    for label, query in GITHUB_SEARCH_QUERIES:
        url = (
            f"https://api.github.com/search/repositories"
            f"?q={query}+created:>{since_date}&sort=stars&order=desc&per_page=8"
        )
        try:
            resp = requests.get(url, headers=gh_headers, timeout=12)
            if resp.status_code != 200:
                print(f"[launch_wrapper_bot] GitHub '{label}' HTTP {resp.status_code}")
                continue
            items = resp.json().get("items", [])
        except Exception as e:
            print(f"[launch_wrapper_bot] GitHub '{label}' error: {e}")
            continue

        for repo in items[:5]:
            full_name = repo.get("full_name", "")
            if not full_name or full_name in seen_repos:
                continue
            seen_repos.add(full_name)

            stars = int(repo.get("stargazers_count") or 0)
            lang = repo.get("language") or "Unknown"
            desc = (repo.get("description") or "").strip()
            topics = repo.get("topics") or []
            html_url = repo.get("html_url") or ""

            if not desc:
                continue

            low = f"{full_name} {desc} {' '.join(topics)} {lang}".lower()
            if any(k in low for k in ("android", "kotlin", "flutter", "jetpack", "apk")):
                platform = "Android"
                angle = "Mã nguồn mở Android tăng sao nhanh → Tham khảo kiến trúc/Clone cải tiến UX lên Play Store."
            elif "cli" in label.lower() or lang.lower() in ("python", "rust", "go"):
                platform = "Android + Web"
                angle = "Tool CLI/Dev tăng sao nhanh → Cơ hội BỌC UI thành WebApp 1-chạm hoặc App Android cho người phổ thông."
            else:
                platform = "WebApp"
                angle = "WebApp/PWA mã nguồn mở đang hot → Có thể triển khai SaaS hoặc đóng gói thành Android App."

            engagement = min(98.0, 62.0 + min(36.0, stars * 0.08))
            signals.append(
                {
                    "source_bot": "launch_wrapper_bot",
                    "source_name": f"GitHub Trending ({label})",
                    "signal_type": "github_wrapper_candidate",
                    "market": "US",
                    "platform_hint": platform,
                    "title": f"[GitHub {stars}★ | {lang}] {full_name}",
                    "summary": (
                        f"Repo mới tạo gần đây đạt {stars}★ ({lang}). Topics: {', '.join(topics[:6])}. "
                        f"Mô tả: {desc}. Góc khai thác: {angle}"
                    ),
                    "url": html_url,
                    "engagement_score": round(engagement, 1),
                    "metadata": {
                        "stars": stars,
                        "language": lang,
                        "topics": topics[:8],
                        "category": label,
                    },
                }
            )
    return signals


def scan_devto_showdev(limit: int = 6) -> list[dict[str, Any]]:
    """Scan Dev.to ShowDev and Android builder articles for practical indie side-project ideas."""
    signals: list[dict[str, Any]] = []
    seen_ids: set[int] = set()
    for tag, platform in [("android", "Android"), ("showdev", "Android + Web")]:
        try:
            resp = requests.get(
                f"https://dev.to/api/articles?tag={tag}&top=14&per_page=8",
                headers=HEADERS,
                timeout=10,
            )
            resp.raise_for_status()
            articles = resp.json()
        except Exception as e:
            print(f"[launch_wrapper_bot] Dev.to #{tag} error: {e}")
            continue

        for art in articles[: max(2, limit // 2)]:
            aid = int(art.get("id") or 0)
            if aid in seen_ids:
                continue
            seen_ids.add(aid)
            title = (art.get("title") or "").strip()
            desc = (art.get("description") or "").strip()
            reactions = int(art.get("public_reactions_count") or 0)
            if not title or reactions < 5:
                continue
            signals.append(
                {
                    "source_bot": "launch_wrapper_bot",
                    "source_name": f"Dev.to #{tag}",
                    "signal_type": "devto_indie_launch",
                    "market": "US",
                    "platform_hint": platform,
                    "title": f"[Dev.to {reactions}♥] {title}",
                    "summary": f"Bài viết indie dev trên Dev.to (#{tag}, {reactions} reactions): {desc}",
                    "url": art.get("url", ""),
                    "engagement_score": min(85.0, 58.0 + reactions * 0.4),
                    "metadata": {"tag": tag, "reactions": reactions},
                }
            )
    return signals


def run(full: bool = False) -> list[dict[str, Any]]:
    print("-> [Bot 3: launch_wrapper_bot] Scanning Product Hunt, GitHub fast-growing repos & Dev.to...")
    signals: list[dict[str, Any]] = []
    signals.extend(scan_product_hunt_feed(limit=15 if full else 10))
    signals.extend(scan_github_fast_growing(days_back=45 if full else 30))
    signals.extend(scan_devto_showdev(limit=8 if full else 6))
    print(f"   [launch_wrapper_bot] Collected {len(signals)} raw signals.")
    return signals
