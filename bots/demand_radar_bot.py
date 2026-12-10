"""Bot 4: DemandRadarBot — Google Autocomplete (US + VN) ASO/SEO demand clusters and Google Trends spikes."""

from __future__ import annotations

import datetime
import time
import xml.etree.ElementTree as ET
from typing import Any
from urllib.parse import quote_plus

import requests

from config import AUTOCOMPLETE_SEEDS, TRENDS_FEEDS, USER_AGENT

HEADERS = {"User-Agent": USER_AGENT}

# Rotating modifiers to discover fresh long-tail utility searches every day
MODIFIERS_EN = ["pdf", "photo", "money", "notes", "music", "work", "sleep", "habit", "video", "file", "budget", "timer"]
MODIFIERS_VN = ["tính", "quản lý", "chỉnh ảnh", "ghi chú", "lịch", "đếm", "học", "ngủ", "tiền", "tài liệu", "chấm công", "video"]

TECH_TREND_KEYWORDS = {
    "app", "android", "iphone", "ios", "ai", "tool", "calculator", "converter",
    "scanner", "tracker", "download", "video", "photo", "pdf", "editor", "game",
    "vpn", "wifi", "calendar", "weather", "tax", "budget", "fitness", "sleep",
    "ứng dụng", "phần mềm", "tải", "công cụ", "lịch", "tính", "chuyển đổi",
    "ghép ảnh", "video", "học", "tra cứu", "giá vàng", "tỷ giá", "lãi suất",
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
    """Query Google Autocomplete for US & VN Android/Web utility search intent clusters."""
    signals: list[dict[str, Any]] = []
    day_idx = datetime.datetime.now(datetime.timezone.utc).timetuple().tm_yday

    for market, lang, seed in AUTOCOMPLETE_SEEDS:
        mods = MODIFIERS_VN if lang == "vi" else MODIFIERS_EN
        collected: list[str] = []

        # Base seed query + daily rotating modifiers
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
            time.sleep(0.25)

        if not collected:
            continue

        platform = (
            "WebApp"
            if any(k in seed.lower() for k in ("online tool", "web công cụ"))
            else "Android"
        )
        signals.append(
            {
                "source_bot": "demand_radar_bot",
                "source_name": f"Google Autocomplete ({market})",
                "signal_type": "search_demand_cluster",
                "market": market,
                "platform_hint": platform,
                "title": f"[Search Demand {market}] Cụm từ khóa: '{seed.strip()}' ({len(collected)} gợi ý)",
                "summary": (
                    f"Người dùng {market} đang tìm kiếm thực tế trên Google quanh cụm '{seed.strip()}': "
                    + " | ".join(collected[:18])
                ),
                "url": f"https://www.google.com/search?q={quote_plus(seed.strip())}",
                "engagement_score": 76.0 if market == "US" else 74.0,
                "metadata": {
                    "seed": seed,
                    "lang": lang,
                    "suggestions": collected[:20],
                },
            }
        )
    return signals


def scan_google_trends_rss() -> list[dict[str, Any]]:
    """Fetch Google Trends Daily RSS (US + VN) and capture tech/utility/app-adjacent breakout topics."""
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
        all_trends: list[str] = []
        for item in items[:20]:
            title = (item.findtext("title") or "").strip()
            traffic = ""
            for child in item:
                if child.tag.endswith("approx_traffic"):
                    traffic = (child.text or "").strip()
            if not title:
                continue
            entry_str = f"{title} ({traffic})" if traffic else title
            all_trends.append(entry_str)
            if any(kw in title.lower() for kw in TECH_TREND_KEYWORDS):
                matched_trends.append(entry_str)

        chosen = matched_trends if matched_trends else all_trends[:8]
        if chosen:
            signals.append(
                {
                    "source_bot": "demand_radar_bot",
                    "source_name": f"Google Trends {market}",
                    "signal_type": "trends_spike",
                    "market": market,
                    "platform_hint": "Android + Web",
                    "title": f"[Google Trends {market}] Xu hướng tìm kiếm nổi bật hôm nay",
                    "summary": (
                        f"Từ khóa đang tăng vọt trên Google Trends {market} "
                        f"(có thể đánh ngách app ăn trend / tool tra cứu nhanh): "
                        + " | ".join(chosen[:12])
                    ),
                    "url": f"https://trends.google.com/trending?geo={market}",
                    "engagement_score": 70.0 if matched_trends else 58.0,
                    "metadata": {
                        "matched_tech_trends": matched_trends,
                        "top_trends": all_trends[:12],
                    },
                }
            )
    return signals


def run(full: bool = False) -> list[dict[str, Any]]:
    print("-> [Bot 4: demand_radar_bot] Scanning Google Autocomplete (US+VN) & Google Trends...")
    signals: list[dict[str, Any]] = []
    signals.extend(scan_autocomplete_demand(modifiers_per_seed=3 if full else 2))
    signals.extend(scan_google_trends_rss())
    print(f"   [demand_radar_bot] Collected {len(signals)} raw signals.")
    return signals
