"""Bot 3 (v2 Blue Ocean): Unwrapped GitHub CLI/AI/Self-Hosted Tools (zero Android app yet) + Product Hunt Web-to-Android candidates."""

from __future__ import annotations

import datetime
import re
import xml.etree.ElementTree as ET
from typing import Any

import requests

from config import GITHUB_SEARCH_QUERIES, USER_AGENT, get_github_token

HEADERS = {"User-Agent": USER_AGENT}


def scan_product_hunt_feed(limit: int = 10) -> list[dict[str, Any]]:
    """Fetch fresh Product Hunt launches focusing on web/desktop tools lacking an Android version."""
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
            clean = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", raw_content)).strip()
            if not title:
                continue
            low = f"{title} {clean}".lower()
            # Skip pure B2B enterprise dev-infra / APIs that don't translate to solo Android/Web tools
            if any(skip in low for skip in ("enterprise", "b2b sales", "kubernetes", "soc2", "series a", "venture")):
                continue
            platform = "iOS->Android Port" if ("ios" in low or "macos" in low or "mac " in low) and "android" not in low else "Android + Web"
            signals.append(
                {
                    "source_bot": "launch_wrapper_bot",
                    "source_name": "Product Hunt Daily",
                    "signal_type": "product_hunt_launch",
                    "market": "US",
                    "platform_hint": platform,
                    "title": f"[Product Hunt #{idx}] {title}",
                    "summary": (
                        f"Sản phẩm mới ra mắt trên Product Hunt (chưa phổ biến trên Android): {title}. "
                        f"Mô tả: {clean[:650]}. "
                        "Đánh giá cơ hội làm bản Android offline/gọn nhẹ hoặc WebApp/PWA miễn phí cho thị trường VN & Global."
                    ),
                    "url": url,
                    "engagement_score": max(66.0, 86.0 - idx * 1.5),
                    "metadata": {"rank": idx},
                }
            )
    except Exception as e:
        print(f"[launch_wrapper_bot] Product Hunt feed error: {e}")
    return signals


def scan_github_unwrapped_tools(days_back: int = 30) -> list[dict[str, Any]]:
    """Find fast-growing GitHub repos (CLI, self-hosted, local AI/media) that 100% lack a consumer Android/Web UI."""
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

            if not desc or len(desc) < 18:
                continue

            low = f"{full_name} {desc} {' '.join(topics)} {lang}".lower()
            # Filter out pure AI agent coding frameworks/prompts/awesome-lists that aren't consumer app ideas
            if any(b in low for b in ("awesome-", "claude code", "mcp server", "dotfiles", "leetcode", "interview", "benchmark", "dataset")):
                continue

            if "self-hosted" in label.lower() or "self-hosted" in low:
                platform = "Android App"
                angle = "Dự án Self-hosted mới nổi trên GitHub — đa số CHƯA CÓ APP ANDROID NATIVE (Mobile Companion Client) trên Play Store!"
            elif "cli" in label.lower() or lang.lower() in ("python", "rust", "go", "shell"):
                platform = "Android + Web"
                angle = "Tool CLI/Dev mới tạo tăng sao nhanh (CHƯA có app cho người phổ thông) → Bọc thành WebApp 1-chạm hoặc App Android!"
            elif "android" in low or "kotlin" in low or "flutter" in low:
                platform = "Android"
                angle = "Utility Android mã nguồn mở ngách mới tăng sao nhanh → Kiểm chứng khe hở để đóng gói hoàn thiện UX lên Play Store."
            else:
                platform = "WebApp / PWA"
                angle = "Công cụ mới nổi trên GitHub → Biến thành WebApp ăn SEO hoặc PWA cài trên điện thoại."

            engagement = min(98.0, 66.0 + min(32.0, stars * 0.08))
            signals.append(
                {
                    "source_bot": "launch_wrapper_bot",
                    "source_name": f"GitHub New ({label})",
                    "signal_type": "github_wrapper_candidate",
                    "market": "US",
                    "platform_hint": platform,
                    "title": f"[GitHub {stars}★ | {lang}] {full_name}",
                    "summary": (
                        f"Repo mới tạo trong {days_back} ngày đạt {stars}★ ({lang}). Topics: {', '.join(topics[:6])}. "
                        f"Mô tả: {desc}. Cơ hội Blue Ocean: {angle}"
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


def run(full: bool = False) -> list[dict[str, Any]]:
    print("-> [Bot 3 v2: launch_wrapper_bot] Scanning Unwrapped GitHub Tools & Product Hunt Web/iOS Launches...")
    signals: list[dict[str, Any]] = []
    signals.extend(scan_github_unwrapped_tools(days_back=45 if full else 30))
    signals.extend(scan_product_hunt_feed(limit=12 if full else 8))
    print(f"   [launch_wrapper_bot] Collected {len(signals)} wrapper/launch signals.")
    return signals
