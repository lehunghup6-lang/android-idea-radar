"""Bot 5 (NEW in v4): WebExtBot — Chrome Web Store Broken-Wall Extension Miner (VN + Global) & Zero-Install WebApp SEO Radar."""

from __future__ import annotations

import datetime
import json
import re
import time
from typing import Any
from urllib.parse import quote

import requests

from config import CHROME_STORE_NICHES, USER_AGENT

HEADERS = {"User-Agent": USER_AGENT}

EXT_REGEX = re.compile(
    r'\["([a-p]{32})","[^"]*","((?:\\.|[^"\\]){2,95})",(\d(?:\.\d+)?|null),(\d+|null),"[^"]*","((?:\\.|[^"\\]){8,220})"'
)


def _unescape_js(s: str) -> str:
    try:
        return json.loads(f'"{s}"')
    except Exception:
        return s.replace("\\u0026", "&").replace('\\"', '"')


def scan_chrome_web_store(niches_per_run: int = 8) -> list[dict[str, Any]]:
    """Parse live Chrome Web Store search pages to find Extension niches with proven ratings & weak/few competitors."""
    signals: list[dict[str, Any]] = []
    day_idx = datetime.datetime.now(datetime.timezone.utc).timetuple().tm_yday

    vn_list = [n for n in CHROME_STORE_NICHES if n[0] == "VN"]
    us_list = [n for n in CHROME_STORE_NICHES if n[0] == "US"]
    pick_vn = max(3, niches_per_run // 2)
    pick_us = max(3, niches_per_run - pick_vn)

    selected = []
    for i in range(min(pick_vn, len(vn_list))):
        selected.append(vn_list[(day_idx * 2 + i) % len(vn_list)])
    for i in range(min(pick_us, len(us_list))):
        selected.append(us_list[(day_idx * 2 + i) % len(us_list)])

    for market, query in selected:
        url = f"https://chromewebstore.google.com/search/{quote(query)}"
        try:
            resp = requests.get(url, headers=HEADERS, timeout=10)
            if resp.status_code != 200:
                continue
            matches = EXT_REGEX.findall(resp.text)
        except Exception as e:
            print(f"[web_ext_bot] Chrome Web Store '{query}' error: {e}")
            continue

        time.sleep(0.35)
        if not matches:
            continue

        items: list[dict[str, Any]] = []
        seen_ids: set[str] = set()
        for ext_id, raw_name, raw_score, raw_cnt, raw_desc in matches:
            if ext_id in seen_ids:
                continue
            seen_ids.add(ext_id)
            score = round(float(raw_score), 2) if raw_score != "null" else 0.0
            cnt = int(raw_cnt) if raw_cnt != "null" else 0
            items.append(
                {
                    "id": ext_id,
                    "name": _unescape_js(raw_name).strip(),
                    "score": score,
                    "ratings": cnt,
                    "desc": _unescape_js(raw_desc).strip(),
                    "url": f"https://chromewebstore.google.com/detail/{ext_id}",
                }
            )

        if not items:
            continue

        top6 = items[:6]
        total_ratings = sum(x["ratings"] for x in top6)
        strong_ext = sum(1 for x in top6 if x["score"] >= 4.6 and x["ratings"] >= 150)
        weak_leaders = [x for x in top6 if (0 < x["score"] < 4.4 and x["ratings"] >= 10) or (x["score"] < 4.0 and x["ratings"] >= 3)]

        # Skip if already locked by >= 3 giant 4.6*+ extensions with >=150 ratings
        if strong_ext >= 3:
            print(f"   [web_ext_bot] Skipped crowded Chrome Store '{query}' ({strong_ext}/6 strong >=4.6*).")
            continue

        # Need some proof of demand (total ratings >= 25)
        if total_ratings < 25:
            continue

        target = weak_leaders[0] if weak_leaders else top6[0]
        snap = " · ".join(f"{x['name'][:28]} ({x['score']}★, {x['ratings']} ratings)" for x in top6[:4])

        summary = (
            f"Chrome Web Store ({market}) từ khóa '{query}': Tổng {total_ratings:,} đánh giá trong Top 6, "
            f"NHƯNG CHỈ CÓ {strong_ext}/6 extension đạt ≥4.6★ (≥150 ratings) — cạnh tranh nhẹ hơn CH Play gấp nhiều lần! "
            f"Top 4 thực tế: [{snap}]. "
            f"Extension mẫu để làm sạch & ngon hơn: {target['name']} ({target['score']}★, {target['ratings']} ratings) — {target['desc']}"
        )
        engagement = 92.0 if weak_leaders and total_ratings >= 100 else 86.0
        signals.append(
            {
                "source_bot": "web_ext_bot",
                "source_name": f"Chrome Web Store ({market})",
                "signal_type": "chrome_extension_gap",
                "market": market,
                "platform_hint": "Chrome Extension",
                "title": f"[Chrome Ext | Tường {strong_ext}/6 | {total_ratings:,} ratings] '{query}' — {target['name']}",
                "summary": summary,
                "url": target["url"],
                "engagement_score": engagement,
                "metadata": {
                    "query": query,
                    "total_ratings": total_ratings,
                    "strong_ext_count": strong_ext,
                    "target_ext": target,
                },
            }
        )
    return signals


def run(full: bool = False) -> list[dict[str, Any]]:
    print("-> [Bot 5 v4: web_ext_bot] Mining Chrome Web Store Broken-Wall Extensions (VN + US)...")
    signals = scan_chrome_web_store(niches_per_run=14 if full else 8)
    print(f"   [web_ext_bot] Collected {len(signals)} Chrome Extension gap signals.")
    return signals
