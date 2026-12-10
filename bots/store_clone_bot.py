"""Bot 1: StoreCloneBot — Apple App Store iOS->Android Port Finder, Google Play 1-3* Review Pain Miner, and F-Droid Offline Scanner."""

from __future__ import annotations

import datetime
import re
import time
import xml.etree.ElementTree as ET
from collections import Counter
from typing import Any

import requests
from google_play_scraper import Sort, reviews, search as gp_search

from config import (
    APPLE_RSS_FEEDS,
    PAIN_REVIEW_TERMS,
    PLAY_STORE_NICHES,
    SKIP_APP_KEYWORDS,
    USEFUL_IOS_GENRES,
    USER_AGENT,
)

HEADERS = {"User-Agent": USER_AGENT}


def _normalize_name(name: str) -> str:
    clean = re.sub(r"[^a-z0-9\s]", " ", name.lower())
    return re.sub(r"\s+", " ", clean).strip()


def _is_skipped_brand(name: str, artist: str = "") -> bool:
    blob = f"{name} {artist}".lower()
    return any(kw in blob for kw in SKIP_APP_KEYWORDS)


def _match_app_on_play(app_name: str, country: str = "us") -> dict[str, Any]:
    """Check if an iOS app already has a strong Android equivalent on Google Play."""
    base_name = re.split(r"[:\-–—|•]", app_name)[0].strip()
    query = base_name if len(base_name) >= 3 else app_name
    lang = "vi" if country.lower() == "vn" else "en"
    try:
        hits = gp_search(query, lang=lang, country=country.lower(), n_hits=3)
    except Exception:
        return {"status": "lookup_failed"}

    norm_target = _normalize_name(query)
    target_tokens = set(norm_target.split())

    for hit in hits or []:
        title = hit.get("title", "")
        norm_hit = _normalize_name(title)
        hit_tokens = set(norm_hit.split())
        overlap = len(target_tokens & hit_tokens) / max(1, len(target_tokens))
        if norm_target and (norm_target in norm_hit or overlap >= 0.7):
            return {
                "status": "exists",
                "android_title": title,
                "android_id": hit.get("appId"),
                "android_score": round(float(hit.get("score") or 0), 2),
                "android_installs": hit.get("installs", ""),
            }
    return {
        "status": "missing_on_android",
        "closest_android": hits[0].get("title") if hits else "None",
    }


def _parse_apple_entries(data: dict[str, Any]) -> list[dict[str, Any]]:
    """Support both fast itunes.apple.com RSS JSON and marketingtools v2 JSON."""
    feed = data.get("feed", {})
    if "entry" in feed and isinstance(feed["entry"], list):
        parsed = []
        for e in feed["entry"]:
            name = (e.get("im:name", {}) or {}).get("label", "").strip()
            artist = (e.get("im:artist", {}) or {}).get("label", "").strip()
            cat = ((e.get("category", {}) or {}).get("attributes", {}) or {}).get("label", "")
            price = (e.get("im:price", {}) or {}).get("label", "")
            desc = (e.get("summary", {}) or {}).get("label", "").strip()
            link_obj = e.get("link")
            url = ""
            if isinstance(link_obj, list) and link_obj:
                url = (link_obj[0].get("attributes") or {}).get("href", "")
            elif isinstance(link_obj, dict):
                url = (link_obj.get("attributes") or {}).get("href", "")
            parsed.append(
                {
                    "name": name,
                    "artist": artist,
                    "genres": [cat] if cat else [],
                    "price": price,
                    "description": desc[:450],
                    "url": url,
                }
            )
        return parsed

    parsed = []
    for item in feed.get("results", []):
        parsed.append(
            {
                "name": item.get("name", "").strip(),
                "artist": item.get("artistName", "").strip(),
                "genres": [g.get("name", "") for g in item.get("genres", [])],
                "price": "",
                "description": "",
                "url": item.get("url", ""),
            }
        )
    return parsed


def scan_apple_ios_port_gaps(max_checks_per_feed: int = 4) -> list[dict[str, Any]]:
    """Find trending Paid/Free iOS utility apps (US + VN) missing or poorly rated on Android."""
    signals: list[dict[str, Any]] = []
    seen_names: set[str] = set()

    for market, chart_type, url in APPLE_RSS_FEEDS:
        try:
            resp = requests.get(url, headers=HEADERS, timeout=12)
            resp.raise_for_status()
            items = _parse_apple_entries(resp.json())
        except Exception as e:
            print(f"[store_clone_bot] Apple RSS {market}/{chart_type} error: {e}")
            continue

        checked = 0
        for rank, item in enumerate(items, start=1):
            if checked >= max_checks_per_feed:
                break
            name = item["name"]
            artist = item["artist"]
            genres = item["genres"]
            price = item["price"]
            desc = item["description"]
            if not name or _is_skipped_brand(name, artist):
                continue
            if genres and not any(g in USEFUL_IOS_GENRES for g in genres):
                continue
            norm = _normalize_name(name)
            if norm in seen_names:
                continue
            seen_names.add(norm)

            checked += 1
            gp_check = _match_app_on_play(name, country=market.lower())
            time.sleep(0.35)

            status = gp_check.get("status")
            android_score = gp_check.get("android_score", 5.0)
            is_gap = status == "missing_on_android" or (
                status == "exists" and 0 < android_score < 4.15
            )
            # Paid iOS apps are especially strong monetization proof even if Android exists
            if not is_gap and chart_type != "top-paid":
                continue

            if status == "missing_on_android":
                gap_note = (
                    f"KHÔNG THẤY BẢN ANDROID CHÍNH CHỦ trên Google Play {market}! "
                    f"(Đối thủ gần nhất: {gp_check.get('closest_android', 'N/A')}). "
                    "Cơ hội cực tốt để Port/Clone sang Android."
                )
                engagement = 96 if chart_type == "top-paid" else 86
                signal_type = "ios_missing_on_android"
            elif status == "exists" and 0 < android_score < 4.15:
                gap_note = (
                    f"Đã có bản Android ({gp_check.get('android_title')}) nhưng rating thấp "
                    f"({android_score}★, {gp_check.get('android_installs', '')}) → Cơ hội làm bản Android mượt hơn."
                )
                engagement = 89
                signal_type = "ios_weak_android_port"
            else:
                gap_note = (
                    f"App TRẢ PHÍ ({price or 'Paid'}) đang lọt Top #{rank} iOS {market} "
                    f"(Android: {gp_check.get('android_title', 'N/A')} - {android_score}★) → Chứng minh khách sẵn sàng trả tiền."
                )
                engagement = 80
                signal_type = "ios_top_paid_proven"

            price_tag = f" | Giá: {price}" if price and price.lower() != "free" else ""
            summary = (
                f"App iOS #{rank} bảng {chart_type} tại {market}: {name}{price_tag} (Dev: {artist}). "
                f"Thể loại: {', '.join(genres)}. {gap_note} "
                + (f"Mô tả App Store: {desc}" if desc else "")
            )
            signals.append(
                {
                    "source_bot": "store_clone_bot",
                    "source_name": f"App Store {market} ({chart_type})",
                    "signal_type": signal_type,
                    "market": market,
                    "platform_hint": "iOS->Android Port",
                    "title": f"[iOS #{rank} {market}{price_tag}] {name} — {', '.join(genres[:2])}",
                    "summary": summary.strip(),
                    "url": item["url"],
                    "engagement_score": engagement,
                    "metadata": {
                        "ios_rank": rank,
                        "chart_type": chart_type,
                        "price": price,
                        "artist": artist,
                        "genres": genres,
                        "play_check": gp_check,
                    },
                }
            )
    return signals


def scan_play_store_review_pain(niches_per_run: int = 8) -> list[dict[str, Any]]:
    """Search Play Store utility niches (US + VN) and mine 1*-2* reviews for Clone+Fix opportunities."""
    signals: list[dict[str, Any]] = []
    day_idx = datetime.datetime.now(datetime.timezone.utc).timetuple().tm_yday
    total_niches = len(PLAY_STORE_NICHES)

    # Rotate deterministically across US and VN niches every day so daily runs stay fresh
    us_niches = [n for n in PLAY_STORE_NICHES if n[0] == "US"]
    vn_niches = [n for n in PLAY_STORE_NICHES if n[0] == "VN"]
    pick_us = max(1, (niches_per_run * 2) // 3)
    pick_vn = max(1, niches_per_run - pick_us)

    selected = []
    for i in range(min(pick_us, len(us_niches))):
        selected.append(us_niches[(day_idx + i) % len(us_niches)])
    for i in range(min(pick_vn, len(vn_niches))):
        selected.append(vn_niches[(day_idx + i) % len(vn_niches)])

    seen_app_ids: set[str] = set()

    for market, lang, country, query in selected:
        try:
            hits = gp_search(query, lang=lang, country=country, n_hits=5)
        except Exception as e:
            print(f"[store_clone_bot] Play search '{query}' error: {e}")
            continue

        # Sort hits to prefer apps with lower rating or massive install base ripe for disruption
        candidates = []
        for h in hits or []:
            app_id = h.get("appId")
            title = h.get("title", "")
            if not app_id or app_id in seen_app_ids or _is_skipped_brand(title):
                continue
            candidates.append(h)

        # Pick up to 2 apps per niche (prioritizing lower rating <= 4.5 or top result)
        candidates.sort(key=lambda x: float(x.get("score") or 4.5))
        for h in candidates[:2]:
            app_id = h["appId"]
            seen_app_ids.add(app_id)
            title = h.get("title", "")
            score = round(float(h.get("score") or 0), 2)
            installs = h.get("installs") or "N/A"

            bad_reviews: list[str] = []
            pain_counter: Counter[str] = Counter()

            for star in (1, 2):
                try:
                    revs, _ = reviews(
                        app_id,
                        lang=lang,
                        country=country,
                        sort=Sort.NEWEST,
                        count=12,
                        filter_score_with=star,
                    )
                    for rv in revs or []:
                        text = (rv.get("content") or "").strip().replace("\n", " ")
                        if len(text) < 25:
                            continue
                        low = text.lower()
                        matched = [t for t in PAIN_REVIEW_TERMS if t in low]
                        if matched or len(bad_reviews) < 4:
                            for m in matched:
                                pain_counter[m] += 1
                            bad_reviews.append(f"[{star}★] {text[:220]}")
                except Exception:
                    continue
                time.sleep(0.3)

            if not bad_reviews:
                continue

            top_pains = [k for k, _ in pain_counter.most_common(6)]
            quote_block = " | ".join(bad_reviews[:6])
            summary = (
                f"Ngách tìm kiếm ({market}): '{query}'. App: {title} ({app_id}) — "
                f"Rating: {score}★, Lượt tải: {installs}. "
                f"Từ khóa khách chửi nhiều nhất: {', '.join(top_pains) or 'general complaints'}. "
                f"Trích review 1-2★ mới nhất: {quote_block}"
            )
            engagement = 82 + (8 if score and score < 4.2 else 0) + min(10, len(top_pains) * 2)
            signals.append(
                {
                    "source_bot": "store_clone_bot",
                    "source_name": f"Google Play {market} Reviews",
                    "signal_type": "play_review_pain",
                    "market": market,
                    "platform_hint": "Android",
                    "title": f"[Play {market} {score}★ | {installs}] {title} — {query}",
                    "summary": summary,
                    "url": f"https://play.google.com/store/apps/details?id={app_id}",
                    "engagement_score": engagement,
                    "metadata": {
                        "app_id": app_id,
                        "niche_query": query,
                        "rating": score,
                        "installs": installs,
                        "top_pain_terms": top_pains,
                        "sample_reviews": bad_reviews[:6],
                    },
                }
            )
    return signals


def scan_fdroid_offline_apps(limit: int = 8) -> list[dict[str, Any]]:
    """Parse F-Droid Atom feed for clean offline/privacy-first Android utility inspiration."""
    signals: list[dict[str, Any]] = []
    try:
        resp = requests.get("https://f-droid.org/feed.xml", headers=HEADERS, timeout=15)
        resp.raise_for_status()
        root = ET.fromstring(resp.content)
        ns = {"atom": "http://www.w3.org/2005/Atom"}
        entries = root.findall("atom:entry", ns)
        for entry in entries[:limit]:
            title = (entry.findtext("atom:title", "", ns) or "").strip()
            link_el = entry.find("atom:link", ns)
            url = link_el.attrib.get("href", "") if link_el is not None else ""
            raw_summary = (entry.findtext("atom:summary", "", ns) or "").strip()
            clean_summary = re.sub(r"<[^>]+>", " ", raw_summary)
            clean_summary = re.sub(r"\s+", " ", clean_summary).strip()
            if not title or len(clean_summary) < 20:
                continue
            signals.append(
                {
                    "source_bot": "store_clone_bot",
                    "source_name": "F-Droid Open-Source Android",
                    "signal_type": "fdroid_offline_utility",
                    "market": "US",
                    "platform_hint": "Android",
                    "title": f"[F-Droid Offline] {title}",
                    "summary": (
                        f"App Android mã nguồn mở mới cập nhật trên F-Droid (ưu điểm offline/privacy): "
                        f"{clean_summary[:600]}"
                    ),
                    "url": url,
                    "engagement_score": 68,
                    "metadata": {"source": "fdroid"},
                }
            )
    except Exception as e:
        print(f"[store_clone_bot] F-Droid RSS error: {e}")
    return signals


def run(full: bool = False) -> list[dict[str, Any]]:
    print("-> [Bot 1: store_clone_bot] Scanning App Store US+VN, Google Play 1-2* reviews & F-Droid...")
    signals: list[dict[str, Any]] = []
    signals.extend(scan_apple_ios_port_gaps(max_checks_per_feed=6 if full else 4))
    signals.extend(scan_play_store_review_pain(niches_per_run=14 if full else 8))
    signals.extend(scan_fdroid_offline_apps(limit=10 if full else 6))
    print(f"   [store_clone_bot] Collected {len(signals)} raw signals.")
    return signals
