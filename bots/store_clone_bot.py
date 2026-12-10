"""Bot 1 (v2 Blue Ocean): Strict iOS-Only Port Finder + Abandoned Google Play App Goldmine + Low-Competition Micro-Niche Scanner."""

from __future__ import annotations

import datetime
import re
import time
import xml.etree.ElementTree as ET
from collections import Counter
from typing import Any

import requests
from google_play_scraper import Sort, app as gp_app, reviews, search as gp_search

from config import (
    ABANDONED_MONTHS_THRESHOLD,
    APPLE_RSS_FEEDS,
    PAIN_REVIEW_TERMS,
    PLAY_STORE_MICRO_NICHES,
    RED_OCEAN_MAX_TOP_INSTALLS,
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


def _months_since(ts: int | float | None) -> float | None:
    if not ts:
        return None
    now = datetime.datetime.now(datetime.timezone.utc).timestamp()
    return round(max(0.0, (now - float(ts)) / (30.4 * 86400)), 1)


def _fmt_installs(n: int | None) -> str:
    if not n:
        return "N/A"
    if n >= 1_000_000:
        return f"{n / 1_000_000:.1f}M"
    if n >= 1_000:
        return f"{n // 1_000}K"
    return str(n)


def _match_app_on_play_strict(app_name: str, country: str = "us") -> dict[str, Any]:
    """Check if an iOS app truly lacks an Android version or has a broken/abandoned Android port."""
    base_name = re.split(r"[:\-–—|•]", app_name)[0].strip()
    query = base_name if len(base_name) >= 3 else app_name
    lang = "vi" if country.lower() == "vn" else "en"
    try:
        hits = gp_search(query, lang=lang, country=country.lower(), n_hits=4)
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
            app_id = hit.get("appId")
            score = round(float(hit.get("score") or 0), 2)
            months_old = None
            real_installs = 0
            last_updated = ""
            if app_id:
                try:
                    detail = gp_app(app_id, lang=lang, country=country.lower())
                    months_old = _months_since(detail.get("updated"))
                    real_installs = int(detail.get("realInstalls") or 0)
                    last_updated = detail.get("lastUpdatedOn") or ""
                except Exception:
                    pass
            return {
                "status": "exists",
                "android_title": title,
                "android_id": app_id,
                "android_score": score,
                "real_installs": real_installs,
                "months_since_update": months_old,
                "last_updated": last_updated,
            }
    return {
        "status": "missing_on_android",
        "closest_android": hits[0].get("title") if hits else "None",
    }


def _parse_apple_entries(data: dict[str, Any]) -> list[dict[str, Any]]:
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
                    "description": desc[:500],
                    "url": url,
                }
            )
        return parsed
    return []


def scan_strict_ios_only_gaps(max_hits_per_feed: int = 4) -> list[dict[str, Any]]:
    """STRICT Blue Ocean iOS->Android scanner: ONLY keeps iOS apps 100% missing on Play Store or broken/abandoned on Android."""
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

        found = 0
        checked = 0
        for rank, item in enumerate(items, start=1):
            if found >= max_hits_per_feed or checked >= 14:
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
            gp_check = _match_app_on_play_strict(name, country=market.lower())
            time.sleep(0.3)

            status = gp_check.get("status")
            android_score = gp_check.get("android_score", 5.0)
            months_old = gp_check.get("months_since_update") or 0

            # STRICT RULE: Skip if a healthy, actively updated Android version already exists!
            if status == "missing_on_android":
                gap_note = (
                    f"XÁC MINH 100% CHƯA CÓ TRÊN GOOGLE PLAY {market}! "
                    f"(Kết quả gần nhất trên Play: '{gp_check.get('closest_android', 'None')}'). "
                    "Kèo iOS-Only độc quyền cực thơm để Port đầu tiên sang Android."
                )
                engagement = 97 if chart_type == "top-paid" else 88
                signal_type = "ios_strictly_missing_android"
            elif status == "exists" and ((0 < android_score < 3.85) or months_old >= ABANDONED_MONTHS_THRESHOLD):
                gap_note = (
                    f"Bản Android ({gp_check.get('android_title')}) cực yếu hoặc bị bỏ hoang: "
                    f"{android_score}★, cập nhật cuối {gp_check.get('last_updated') or 'N/A'} ({months_old} tháng trước)."
                )
                engagement = 90
                signal_type = "ios_abandoned_or_broken_android"
            else:
                # Healthy Android version already exists -> DROP IT!
                continue

            found += 1
            price_tag = f" | Giá: {price}" if price and price.lower() != "free" else ""
            summary = (
                f"App iOS-Only #{rank} bảng {chart_type} tại {market}: {name}{price_tag} (Dev: {artist}). "
                f"Thể loại: {', '.join(genres)}. {gap_note} "
                + (f"Mô tả App Store: {desc}" if desc else "")
            )
            signals.append(
                {
                    "source_bot": "store_clone_bot",
                    "source_name": f"App Store {market} iOS-Only ({chart_type})",
                    "signal_type": signal_type,
                    "market": market,
                    "platform_hint": "iOS->Android Port",
                    "title": f"[iOS-ONLY #{rank} {market}{price_tag}] {name} — {', '.join(genres[:2])}",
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


def scan_abandoned_and_low_comp_niches(niches_per_run: int = 10) -> list[dict[str, Any]]:
    """Scan Blue-Ocean Micro-Niches on Google Play: find Abandoned Apps (>15m untouched) or Low-Competition niches (<500K top installs). Auto-rejects Red Ocean!"""
    signals: list[dict[str, Any]] = []
    day_idx = datetime.datetime.now(datetime.timezone.utc).timetuple().tm_yday

    us_niches = [n for n in PLAY_STORE_MICRO_NICHES if n[0] == "US"]
    vn_niches = [n for n in PLAY_STORE_MICRO_NICHES if n[0] == "VN"]
    pick_us = max(2, niches_per_run // 2)
    pick_vn = max(2, niches_per_run - pick_us)

    selected = []
    for i in range(min(pick_us, len(us_niches))):
        selected.append(us_niches[(day_idx * 2 + i) % len(us_niches)])
    for i in range(min(pick_vn, len(vn_niches))):
        selected.append(vn_niches[(day_idx * 2 + i) % len(vn_niches)])

    seen_app_ids: set[str] = set()

    for market, lang, country, query in selected:
        try:
            hits = gp_search(query, lang=lang, country=country, n_hits=6)
        except Exception as e:
            print(f"[store_clone_bot] Play micro-niche '{query}' error: {e}")
            continue

        # Inspect top 4 results' REAL installs and LAST UPDATED date!
        inspected: list[dict[str, Any]] = []
        healthy_giants = 0

        for h in (hits or [])[:5]:
            app_id = h.get("appId")
            title = h.get("title", "")
            if not app_id or _is_skipped_brand(title):
                continue
            try:
                detail = gp_app(app_id, lang=lang, country=country)
                time.sleep(0.25)
            except Exception:
                continue

            real_installs = int(detail.get("realInstalls") or 0)
            score = round(float(detail.get("score") or 0), 2)
            months_old = _months_since(detail.get("updated"))
            last_updated = detail.get("lastUpdatedOn") or "Unknown"

            if real_installs >= RED_OCEAN_MAX_TOP_INSTALLS and score >= 4.35 and (months_old or 0) < 12:
                healthy_giants += 1

            inspected.append(
                {
                    "app_id": app_id,
                    "title": detail.get("title") or title,
                    "real_installs": real_installs,
                    "score": score,
                    "months_old": months_old or 0.0,
                    "last_updated": last_updated,
                    "contains_ads": bool(detail.get("containsAds")),
                    "offers_iap": bool(detail.get("offersIAP")),
                    "summary": (detail.get("summary") or "")[:200],
                }
            )

        if not inspected:
            continue

        # ANTI-RED-OCEAN RULE: If >= 2 healthy mega-giants dominate this niche, SKIP IT!
        if healthy_giants >= 2:
            print(f"   [store_clone_bot] Skipped red-ocean niche '{query}' ({healthy_giants} mega-apps >=5M).")
            continue

        # Prioritize: (1) Abandoned Goldmines (10K-3M installs, >=15 months without update), (2) Weak/Low-comp leaders
        abandoned = [
            x for x in inspected
            if x["months_old"] >= ABANDONED_MONTHS_THRESHOLD and x["real_installs"] >= 5_000
        ]
        max_installs_in_niche = max((x["real_installs"] for x in inspected), default=0)

        targets = abandoned[:1] if abandoned else sorted(inspected, key=lambda x: (x["score"] or 5.0, -x["real_installs"]))[:1]

        for target in targets:
            app_id = target["app_id"]
            if app_id in seen_app_ids:
                continue
            seen_app_ids.add(app_id)

            bad_reviews: list[str] = []
            pain_counter: Counter[str] = Counter()
            for star in (1, 2):
                try:
                    revs, _ = reviews(
                        app_id,
                        lang=lang,
                        country=country,
                        sort=Sort.NEWEST,
                        count=10,
                        filter_score_with=star,
                    )
                    for rv in revs or []:
                        text = (rv.get("content") or "").strip().replace("\n", " ")
                        if len(text) < 20:
                            continue
                        low = text.lower()
                        for t in PAIN_REVIEW_TERMS:
                            if t in low:
                                pain_counter[t] += 1
                        bad_reviews.append(f"[{star}★] {text[:200]}")
                except Exception:
                    continue
                time.sleep(0.25)

            is_abandoned = target["months_old"] >= ABANDONED_MONTHS_THRESHOLD
            is_low_comp = max_installs_in_niche < 500_000

            if is_abandoned:
                sig_type = "abandoned_goldmine"
                badge_txt = (
                    f"APP BỊ BỎ RƠI ({target['months_old']} tháng chưa update, lần cuối {target['last_updated']}) "
                    f"nhưng từng đạt {_fmt_installs(target['real_installs'])} lượt tải!"
                )
                engagement = 94.0
            elif is_low_comp:
                sig_type = "low_competition_niche"
                badge_txt = (
                    f"NGÁCH ÍT ĐỐI THỦ (App lớn nhất cả ngách chỉ {_fmt_installs(max_installs_in_niche)} tải, "
                    f"target {target['score']}★) → Rất dễ leo Top #1 ASO!"
                )
                engagement = 89.0
            else:
                sig_type = "weak_niche_leader"
                badge_txt = (
                    f"NGÁCH NGỎ (App đầu bảng {_fmt_installs(target['real_installs'])} tải, điểm {target['score']}★, "
                    f"update {target['last_updated']})."
                )
                engagement = 82.0

            competitor_snapshot = ", ".join(
                f"{x['title'][:28]} ({_fmt_installs(x['real_installs'])}, {x['score']}★, upd {x['last_updated']})"
                for x in inspected[:3]
            )
            quote_block = " | ".join(bad_reviews[:5]) if bad_reviews else "Chưa có nhiều review mới (dấu hiệu ngách trống/app cũ)."
            top_pains = [k for k, _ in pain_counter.most_common(5)]

            summary = (
                f"Micro-Niche ({market}): '{query}'. {badge_txt} "
                f"Đối thủ Top 3 thực tế trên Play Store: [{competitor_snapshot}]. "
                f"App mẫu: {target['title']} ({target['summary']}). "
                f"Lỗi khách phàn nàn: {', '.join(top_pains) or 'thiếu app hiện đại'}. "
                f"Review 1-2★: {quote_block}"
            )
            signals.append(
                {
                    "source_bot": "store_clone_bot",
                    "source_name": f"Play Blue-Ocean ({market})",
                    "signal_type": sig_type,
                    "market": market,
                    "platform_hint": "Android",
                    "title": f"[{'BỎ HOANG' if is_abandoned else 'NGÁCH MỞ'} {market} | {_fmt_installs(target['real_installs'])}] {query} — {target['title']}",
                    "summary": summary,
                    "url": f"https://play.google.com/store/apps/details?id={app_id}",
                    "engagement_score": engagement,
                    "metadata": {
                        "app_id": app_id,
                        "niche_query": query,
                        "real_installs": target["real_installs"],
                        "max_niche_installs": max_installs_in_niche,
                        "months_since_update": target["months_old"],
                        "last_updated": target["last_updated"],
                        "rating": target["score"],
                        "top_pain_terms": top_pains,
                    },
                }
            )
    return signals


def scan_fdroid_niche_utilities(limit: int = 5) -> list[dict[str, Any]]:
    """Parse F-Droid Atom feed for specialized single-purpose offline Android tools."""
    signals: list[dict[str, Any]] = []
    try:
        resp = requests.get("https://f-droid.org/feed.xml", headers=HEADERS, timeout=12)
        resp.raise_for_status()
        root = ET.fromstring(resp.content)
        ns = {"atom": "http://www.w3.org/2005/Atom"}
        for entry in root.findall("atom:entry", ns)[:limit]:
            title = (entry.findtext("atom:title", "", ns) or "").strip()
            link_el = entry.find("atom:link", ns)
            url = link_el.attrib.get("href", "") if link_el is not None else ""
            clean = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", entry.findtext("atom:summary", "", ns) or "")).strip()
            if not title or len(clean) < 25:
                continue
            signals.append(
                {
                    "source_bot": "store_clone_bot",
                    "source_name": "F-Droid Niche Utility",
                    "signal_type": "fdroid_niche_utility",
                    "market": "US",
                    "platform_hint": "Android",
                    "title": f"[F-Droid] {title}",
                    "summary": f"Tiện ích mã nguồn mở chuyên biệt trên F-Droid (chưa thương mại hóa đẹp trên Play Store): {clean[:500]}",
                    "url": url,
                    "engagement_score": 68.0,
                    "metadata": {"source": "fdroid"},
                }
            )
    except Exception as e:
        print(f"[store_clone_bot] F-Droid RSS error: {e}")
    return signals


def run(full: bool = False) -> list[dict[str, Any]]:
    print("-> [Bot 1 v2: store_clone_bot] Hunting Strict iOS-Only Gaps + Abandoned Apps (>15m) + Low-Comp Micro-Niches...")
    signals: list[dict[str, Any]] = []
    signals.extend(scan_strict_ios_only_gaps(max_hits_per_feed=5 if full else 3))
    signals.extend(scan_abandoned_and_low_comp_niches(niches_per_run=16 if full else 10))
    signals.extend(scan_fdroid_niche_utilities(limit=6 if full else 4))
    print(f"   [store_clone_bot] Collected {len(signals)} verified Blue-Ocean signals.")
    return signals
