"""Bot 4 (v2 Blue Ocean): Missing-App & Hyper-Niche Google Autocomplete (US + VN) + Google Trends."""

from __future__ import annotations

import datetime
import time
import xml.etree.ElementTree as ET
from typing import Any
from urllib.parse import quote_plus

import requests

from config import AUTOCOMPLETE_SEEDS, TRENDS_FEEDS, USER_AGENT

HEADERS = {"User-Agent": USER_AGENT}

# Niche/trade/automation modifiers rather than red-ocean generics
MODIFIERS_EN = [
    "track ", "calculate ", "log ", "remind ", "convert ", "count ",
    "fish", "plant", "pet", "wood", "car", "shift", "rent", "garden",
]
MODIFIERS_VN = [
    "thợ ", "chủ quán ", "phòng trọ ", "tính tiền ", "xe máy ", "cây cảnh ",
    "thú cưng ", "nông ", "xây dựng ", "lịch trực ", "chụp ảnh thẻ ", "đọc tiền ",
]

TECH_TREND_KEYWORDS = {
    "app", "android", "iphone", "ios", "ai", "tool", "calculator", "converter",
    "scanner", "tracker", "download", "video", "photo", "pdf", "editor",
    "calendar", "tax", "budget", "fitness", "sleep", "pickleball",
    "ứng dụng", "phần mềm", "công cụ", "lịch", "tính", "chuyển đổi",
    "tra cứu", "giá vàng", "tỷ giá", "lãi suất", "tiền điện", "bảo hiểm",
}


def _fetch_suggestions(query: str, lang: str) -> list[str]:
    url = (
        f"https://suggestqueries.google.com/complete/search"
        f"?client=firefox&hl={lang}&q={quote_plus(query)}"
    )
    resp = requests.get(url, headers=HEADERS, timeout=8)
    resp.raise_for_status()
    data = resp.json()
    if isinstance(data, list) and len(data) >= 2 and isinstance(data[1], list):
        return [str(x).strip() for x in data[1] if str(x).strip()]
    return []


def scan_autocomplete_demand(modifiers_per_seed: int = 2) -> list[dict[str, Any]]:
    """Query Google Autocomplete for US & VN unmet-need and trade/hobbyist utility searches."""
    signals: list[dict[str, Any]] = []
    day_idx = datetime.datetime.now(datetime.timezone.utc).timetuple().tm_yday

    for market, lang, seed in AUTOCOMPLETE_SEEDS:
        mods = MODIFIERS_VN if lang == "vi" else MODIFIERS_EN
        collected: list[str] = []

        queries = [seed]
        for i in range(modifiers_per_seed):
            mod = mods[(day_idx + i) % len(mods)]
            queries.append(f"{seed}{mod}")

        for q in queries:
            try:
                sugs = _fetch_suggestions(q, lang=lang)
                for s in sugs:
                    if s.lower() not in [c.lower() for c in collected]:
                        collected.append(s)
            except Exception as e:
                print(f"[demand_radar_bot] Suggest '{q}' error: {e}")
            time.sleep(0.22)

        if not collected:
            continue

        platform = (
            "WebApp / PWA"
            if any(k in seed.lower() for k in ("online tool", "web công cụ"))
            else "Android"
        )
        signals.append(
            {
                "source_bot": "demand_radar_bot",
                "source_name": f"Google Unmet Demand ({market})",
                "signal_type": "search_demand_cluster",
                "market": market,
                "platform_hint": platform,
                "title": f"[Nhu cầu tìm kiếm {market}] '{seed.strip()}' ({len(collected)} cụm từ thật)",
                "summary": (
                    f"Người dùng {market} đang tìm trên Google quanh cụm '{seed.strip()}' "
                    "(ưu tiên lọc ra những nhu cầu ngách hẹp CHƯA có app lớn chiếm lĩnh): "
                    + " | ".join(collected[:20])
                ),
                "url": f"https://www.google.com/search?q={quote_plus(seed.strip())}",
                "engagement_score": 78.0 if market == "VN" else 76.0,
                "metadata": {
                    "seed": seed,
                    "lang": lang,
                    "suggestions": collected[:20],
                },
            }
        )
    return signals


def scan_google_trends_rss() -> list[dict[str, Any]]:
    signals: list[dict[str, Any]] = []
    for market, url in TRENDS_FEEDS:
        try:
            resp = requests.get(url, headers=HEADERS, timeout=10)
            resp.raise_for_status()
            root = ET.fromstring(resp.content)
            items = root.findall(".//item")
        except Exception as e:
            print(f"[demand_radar_bot] Google Trends {market} error: {e}")
            continue

        matched_trends: list[str] = []
        for item in items[:25]:
            title = (item.findtext("title") or "").strip()
            traffic = ""
            for child in item:
                if child.tag.endswith("approx_traffic"):
                    traffic = (child.text or "").strip()
            if title and any(kw in title.lower() for kw in TECH_TREND_KEYWORDS):
                matched_trends.append(f"{title} ({traffic})" if traffic else title)

        if matched_trends:
            signals.append(
                {
                    "source_bot": "demand_radar_bot",
                    "source_name": f"Google Trends {market}",
                    "signal_type": "trends_spike",
                    "market": market,
                    "platform_hint": "Android + Web",
                    "title": f"[Google Trends Tech/Utility {market}] Từ khóa tăng vọt hôm nay",
                    "summary": "Xu hướng tìm kiếm công cụ/tiện ích đang tăng mạnh: " + " | ".join(matched_trends[:12]),
                    "url": f"https://trends.google.com/trending?geo={market}",
                    "engagement_score": 72.0,
                    "metadata": {"matched_tech_trends": matched_trends},
                }
            )
    return signals


def run(full: bool = False) -> list[dict[str, Any]]:
    print("-> [Bot 4 v2: demand_radar_bot] Scanning Unmet-Need Autocomplete (US+VN) & Tech Trends...")
    signals: list[dict[str, Any]] = []
    signals.extend(scan_autocomplete_demand(modifiers_per_seed=3 if full else 2))
    signals.extend(scan_google_trends_rss())
    print(f"   [demand_radar_bot] Collected {len(signals)} demand signals.")
    return signals
