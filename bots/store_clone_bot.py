"""Bot 1 (v4 Wall-Killer): Strict Top-6 Head-Keyword Wall Auditor + Proven-Demand iOS Ports."""

from __future__ import annotations

import datetime
import re
import time
from collections import Counter
from typing import Any

import requests
from google_play_scraper import Sort, app as gp_app, reviews, search as gp_search

from config import (
    ABANDONED_MONTHS_THRESHOLD,
    APPLE_RSS_FEEDS,
    IOS_BREAKOUT_MAX_MONTHS,
    IOS_BREAKOUT_MIN_RATINGS,
    IOS_MIN_PROVEN_RATINGS,
    LOCKED_WALL_COUNT,
    MIN_TOP6_DEMAND_US,
    MIN_TOP6_DEMAND_VN,
    PAIN_REVIEW_TERMS,
    PLAY_STORE_HEAD_KEYWORDS,
    SKIP_APP_KEYWORDS,
    USEFUL_IOS_GENRES,
    USER_AGENT,
    WALL_MAX_UPDATED_MONTHS,
    WALL_MIN_INSTALLS,
    WALL_MIN_RATING,
    YOUNG_APP_MAX_AGE_MONTHS,
    YOUNG_APP_MIN_INSTALLS,
)

HEADERS = {"User-Agent": USER_AGENT}


def _normalize_name(name: str) -> str:
    clean = re.sub(r"[^a-z0-9\s]", " ", name.lower())
    return re.sub(r"\s+", " ", clean).strip()


def _is_skipped_brand(name: str, artist: str = "") -> bool:
    blob = f"{name} {artist}".lower()
    return any(kw in blob for kw in SKIP_APP_KEYWORDS)


def _months_since_ts(ts: int | float | None) -> float | None:
    if not ts:
        return None
    now = datetime.datetime.now(datetime.timezone.utc).timestamp()
    return round(max(0.0, (now - float(ts)) / (30.4 * 86400)), 1)


def parse_play_release_months(released_str: str | None) -> float | None:
    """Parse Google Play released date in both English ('Oct 30, 2025') and Vietnamese ('15 thg 10, 2025')."""
    if not released_str:
        return None
    s = released_str.strip()
    dt: datetime.datetime | None = None

    m_vi = re.match(r"^(\d{1,2})\s+thg\s+(\d{1,2}),?\s+(\d{4})$", s, flags=re.IGNORECASE)
    if m_vi:
        try:
            dt = datetime.datetime(int(m_vi.group(3)), int(m_vi.group(2)), int(m_vi.group(1)), tzinfo=datetime.timezone.utc)
        except ValueError:
            dt = None

    if dt is None:
        for fmt in ("%b %d, %Y", "%B %d, %Y", "%d %b %Y", "%Y-%m-%d"):
            try:
                dt = datetime.datetime.strptime(s, fmt).replace(tzinfo=datetime.timezone.utc)
                break
            except ValueError:
                continue

    if dt is None:
        return None
    now = datetime.datetime.now(datetime.timezone.utc)
    return round(max(0.0, (now - dt).days / 30.4), 1)


def _months_since_iso(iso_str: str | None) -> float | None:
    if not iso_str:
        return None
    try:
        dt = datetime.datetime.strptime(iso_str[:10], "%Y-%m-%d").replace(tzinfo=datetime.timezone.utc)
        now = datetime.datetime.now(datetime.timezone.utc)
        return round(max(0.0, (now - dt).days / 30.4), 1)
    except Exception:
        return None


def fmt_installs(n: int | None) -> str:
    if not n:
        return "0"
    if n >= 1_000_000:
        return f"{n / 1_000_000:.1f}M"
    if n >= 1_000:
        return f"{n // 1_000}K"
    return str(n)


def audit_play_screen1_wall(head_keyword: str, lang: str = "en", country: str = "us") -> dict[str, Any]:
    """Audit the EXACT Top-6 Screen-1 grid a real user sees on Google Play for a short head keyword.
    Counts how many of Top 6 are strong healthy apps (>=4.5* AND >=50K installs AND updated <15m).
    If strong_wall_count >= 3 -> LOCKED WALL (like 'ảnh thẻ' 4/6 and 'ôn thi gplx' 4/6)!
    """
    try:
        hits = gp_search(head_keyword, lang=lang, country=country, n_hits=8)
    except Exception as e:
        return {"ok": False, "error": str(e)}

    inspected: list[dict[str, Any]] = []
    for h in (hits or [])[:6]:
        app_id = h.get("appId")
        if not app_id:
            continue
        try:
            d = gp_app(app_id, lang=lang, country=country)
            time.sleep(0.18)
        except Exception:
            continue

        real_installs = int(d.get("realInstalls") or 0)
        score = round(float(d.get("score") or 0), 2)
        months_upd = _months_since_ts(d.get("updated"))
        age_months = parse_play_release_months(d.get("released"))
        is_strong_wall = (
            score >= WALL_MIN_RATING
            and real_installs >= WALL_MIN_INSTALLS
            and (months_upd is None or months_upd < WALL_MAX_UPDATED_MONTHS)
        )
        inspected.append(
            {
                "app_id": app_id,
                "title": (d.get("title") or h.get("title") or "")[:30],
                "real_installs": real_installs,
                "score": score,
                "months_upd": months_upd if months_upd is not None else 0.0,
                "age_months": age_months,
                "released": d.get("released") or "N/A",
                "last_updated": d.get("lastUpdatedOn") or "N/A",
                "summary": (d.get("summary") or "")[:200],
                "is_strong_wall": is_strong_wall,
            }
        )

    total_checked = len(inspected)
    strong_wall_count = sum(1 for x in inspected if x["is_strong_wall"])
    rated_scores = [x["score"] for x in inspected if x["score"] > 0]
    avg_score = round(sum(rated_scores) / len(rated_scores), 2) if rated_scores else 0.0
    top6_demand = sum(x["real_installs"] for x in inspected)

    young_breakouts = [
        x for x in inspected
        if x["age_months"] is not None
        and x["age_months"] <= YOUNG_APP_MAX_AGE_MONTHS
        and YOUNG_APP_MIN_INSTALLS <= x["real_installs"] <= 15_000_000
    ]
    abandoned_big = [
        x for x in inspected
        if x["real_installs"] >= 80_000 and x["months_upd"] >= ABANDONED_MONTHS_THRESHOLD
    ]
    weak_big = [
        x for x in inspected
        if x["real_installs"] >= 80_000 and 0 < x["score"] < 4.25
    ]

    snap = " · ".join(
        f"{x['title']} ({fmt_installs(x['real_installs'])}, {x['score']}★)"
        for x in inspected[:5]
    )

    return {
        "ok": True,
        "head_keyword": head_keyword,
        "country": country.upper(),
        "total_checked": total_checked,
        "strong_wall_count": strong_wall_count,
        "is_locked_wall": strong_wall_count >= LOCKED_WALL_COUNT,
        "avg_score": avg_score,
        "top6_demand": top6_demand,
        "young_breakouts": young_breakouts,
        "abandoned_big": abandoned_big,
        "weak_big": weak_big,
        "inspected": inspected,
        "snapshot": snap,
    }


def _batch_itunes_lookup(app_ids: list[str], country: str) -> dict[str, dict[str, Any]]:
    if not app_ids:
        return {}
    out: dict[str, dict[str, Any]] = {}
    for start in range(0, len(app_ids), 40):
        chunk = app_ids[start : start + 40]
        try:
            r = requests.get(
                "https://itunes.apple.com/lookup",
                params={"id": ",".join(chunk), "country": country.lower()},
                headers=HEADERS,
                timeout=12,
            )
            r.raise_for_status()
            for item in r.json().get("results", []):
                tid = str(item.get("trackId") or "")
                if tid:
                    out[tid] = item
        except Exception as e:
            print(f"[store_clone_bot] iTunes Lookup ({country}) error: {e}")
    return out


def _match_app_on_play(app_name: str, country: str = "us") -> dict[str, Any]:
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
                    months_old = _months_since_ts(detail.get("updated"))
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
    parsed = []
    for e in feed.get("entry", []) if isinstance(feed.get("entry"), list) else []:
        app_id = ((e.get("id", {}) or {}).get("attributes", {}) or {}).get("im:id", "")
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
                "id": str(app_id),
                "name": name,
                "artist": artist,
                "genres": [cat] if cat else [],
                "price": price,
                "description": desc[:480],
                "url": url,
            }
        )
    return parsed


def scan_ios_proven_demand_gaps(max_hits_per_feed: int = 3) -> list[dict[str, Any]]:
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

        candidates = []
        for rank, item in enumerate(items, start=1):
            if not item["name"] or not item["id"] or _is_skipped_brand(item["name"], item["artist"]):
                continue
            if item["genres"] and not any(g in USEFUL_IOS_GENRES for g in item["genres"]):
                continue
            norm = _normalize_name(item["name"])
            if norm in seen_names:
                continue
            candidates.append((rank, item, norm))

        lookup_local = _batch_itunes_lookup([c[1]["id"] for c in candidates], country=market)
        lookup_us = _batch_itunes_lookup([c[1]["id"] for c in candidates], country="us") if market != "US" else lookup_local

        found = 0
        checked = 0
        for rank, item, norm in candidates:
            if found >= max_hits_per_feed or checked >= 14:
                break
            info = lookup_local.get(item["id"]) or lookup_us.get(item["id"]) or {}
            info_us = lookup_us.get(item["id"]) or {}

            ratings_count = max(int(info.get("userRatingCount") or 0), int(info_us.get("userRatingCount") or 0))
            ios_score = round(float(info.get("averageUserRating") or info_us.get("averageUserRating") or 0), 2)
            release_date = (info.get("releaseDate") or info_us.get("releaseDate") or "")[:10]
            age_months = _months_since_iso(release_date) or 99.0
            price_fmt = info.get("formattedPrice") or item["price"]

            is_proven_big = ratings_count >= IOS_MIN_PROVEN_RATINGS
            is_fast_breakout = age_months <= IOS_BREAKOUT_MAX_MONTHS and ratings_count >= IOS_BREAKOUT_MIN_RATINGS
            if not (is_proven_big or is_fast_breakout):
                continue

            seen_names.add(norm)
            checked += 1
            gp_check = _match_app_on_play(item["name"], country=market.lower())
            time.sleep(0.25)

            status = gp_check.get("status")
            android_score = gp_check.get("android_score", 5.0)
            months_old = gp_check.get("months_since_update") or 0

            if status == "missing_on_android":
                gap_note = (
                    f"CẦU THẬT ({ratings_count:,} đánh giá iOS, {ios_score}★) "
                    f"NHƯNG CHƯA CÓ BẢN ANDROID CHÍNH CHỦ trên Play {market}!"
                )
                engagement = 97.0 if ratings_count >= 2000 else 92.0
                signal_type = "ios_proven_demand_gap"
            elif status == "exists" and ((0 < android_score < 3.95) or months_old >= ABANDONED_MONTHS_THRESHOLD):
                gap_note = (
                    f"CẦU LỚN ({ratings_count:,} đánh giá iOS) NHƯNG bản Android ({gp_check.get('android_title')}) "
                    f"cực tệ: {android_score}★, update cuối {gp_check.get('last_updated') or 'N/A'}."
                )
                engagement = 94.0
                signal_type = "ios_proven_weak_android"
            else:
                continue

            found += 1
            price_tag = f" | {price_fmt}" if price_fmt and price_fmt.lower() != "free" else ""
            summary = (
                f"App iOS ĐÔNG KHÁCH #{rank} ({market} {chart_type}): {item['name']}{price_tag} "
                f"— {ratings_count:,} ratings ({ios_score}★), phát hành {release_date}. "
                f"Thể loại: {', '.join(item['genres'])}. {gap_note} "
                + (f"Mô tả: {item['description']}" if item["description"] else "")
            )
            signals.append(
                {
                    "source_bot": "store_clone_bot",
                    "source_name": f"App Store {market} ({ratings_count:,}★)",
                    "signal_type": signal_type,
                    "market": market,
                    "platform_hint": "iOS->Android Port",
                    "title": f"[iOS {ratings_count:,} ratings{price_tag}] {item['name']} — {', '.join(item['genres'][:2])}",
                    "summary": summary.strip(),
                    "url": item["url"],
                    "engagement_score": engagement,
                    "metadata": {
                        "ios_ratings_count": ratings_count,
                        "ios_score": ios_score,
                        "release_date": release_date,
                        "play_check": gp_check,
                    },
                }
            )
    return signals


def scan_play_broken_walls(keywords_per_run: int = 12) -> list[dict[str, Any]]:
    """Scan SHORT HEAD KEYWORDS on Google Play (US + VN) and ONLY keep niches where Screen 1 is NOT a Locked Wall (<3/6 apps >=4.5* & >=50K)!"""
    signals: list[dict[str, Any]] = []
    day_idx = datetime.datetime.now(datetime.timezone.utc).timetuple().tm_yday

    vn_kws = [k for k in PLAY_STORE_HEAD_KEYWORDS if k[0] == "VN"]
    us_kws = [k for k in PLAY_STORE_HEAD_KEYWORDS if k[0] == "US"]
    pick_vn = max(4, keywords_per_run // 2)
    pick_us = max(4, keywords_per_run - pick_vn)

    selected = []
    for i in range(min(pick_vn, len(vn_kws))):
        selected.append(vn_kws[(day_idx * 2 + i) % len(vn_kws)])
    for i in range(min(pick_us, len(us_kws))):
        selected.append(us_kws[(day_idx * 2 + i) % len(us_kws)])

    seen_app_ids: set[str] = set()

    for market, lang, country, head_kw in selected:
        audit = audit_play_screen1_wall(head_kw, lang=lang, country=country)
        if not audit.get("ok") or not audit.get("inspected"):
            continue

        wall_cnt = audit["strong_wall_count"]
        total_checked = audit["total_checked"]
        top6_demand = audit["top6_demand"]
        min_req = MIN_TOP6_DEMAND_VN if market == "VN" else MIN_TOP6_DEMAND_US

        # RULE 1: BRUTAL WALL-KILLER! If >= 3 of Top 6 are >=4.5* & >=50K -> DROP IMMEDIATELY!
        if audit["is_locked_wall"]:
            print(
                f"   [wall_killer] KILLED '{head_kw}' ({market}): TƯỜNG ĐẶC {wall_cnt}/{total_checked} app >=4.5* (>=50K)!"
            )
            continue

        # RULE 2: GHOST TOWN KILLER! Drop if Top 6 total installs is tiny (<180K VN / <300K US)
        if top6_demand < min_req:
            print(
                f"   [wall_killer] Skipped low-volume '{head_kw}' ({market}): Top6 sum only {fmt_installs(top6_demand)}."
            )
            continue

        # Pick best weak / abandoned / young target from this verified BROKEN-WALL niche!
        targets = audit["weak_big"][:1] or audit["abandoned_big"][:1] or audit["young_breakouts"][:1] or audit["inspected"][:1]
        target = targets[0]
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
                    count=12,
                    filter_score_with=star,
                )
                for rv in revs or []:
                    text = (rv.get("content") or "").strip().replace("\n", " ")
                    if len(text) < 22:
                        continue
                    low = text.lower()
                    for t in PAIN_REVIEW_TERMS:
                        if t in low:
                            pain_counter[t] += 1
                    bad_reviews.append(f"[{star}★] {text[:210]}")
            except Exception:
                continue
            time.sleep(0.2)

        top_pains = [k for k, _ in pain_counter.most_common(6)]
        quote_block = " | ".join(bad_reviews[:6]) if bad_reviews else "Cả màn hình đầu đều đánh giá trung bình/yếu."
        sig_type = "broken_wall_goldmine" if wall_cnt <= 1 else "open_wall_opportunity"
        engagement = 97.0 if wall_cnt == 0 else (94.0 if wall_cnt == 1 else 88.0)

        summary = (
            f"XÁC MINH KHE HỞ THẬT ({market}) cho từ khóa gốc '{head_kw}': "
            f"Tường Top 6 CHỈ CÓ {wall_cnt}/{total_checked} app ≥4.5★ (≥50K tải), điểm TB Top 6: {audit['avg_score']}★, "
            f"NHƯNG TỔNG CẦU RẤT LỚN: {fmt_installs(top6_demand)} lượt tải! "
            f"Top 5 thực tế màn hình đầu: [{audit['snapshot']}]. "
            f"App yếu mẫu: {target['title']} ({fmt_installs(target['real_installs'])}, {target['score']}★, ra {target['released']}). "
            f"Lỗi bị chửi nhiều nhất: {', '.join(top_pains) or 'UX/quảng cáo/crash'}. "
            f"Review 1-2★: {quote_block}"
        )

        signals.append(
            {
                "source_bot": "store_clone_bot",
                "source_name": f"Play Tường Yếu {wall_cnt}/{total_checked} ({market})",
                "signal_type": sig_type,
                "market": market,
                "platform_hint": "Android",
                "title": f"[TƯỜNG {wall_cnt}/{total_checked} | Cầu {fmt_installs(top6_demand)} | {market}] '{head_kw}' — {target['title']}",
                "summary": summary,
                "url": f"https://play.google.com/store/apps/details?id={app_id}",
                "engagement_score": engagement,
                "metadata": {
                    "head_keyword": head_kw,
                    "wall_count": wall_cnt,
                    "top6_demand": top6_demand,
                    "avg_top6_score": audit["avg_score"],
                    "app_id": app_id,
                    "top_pain_terms": top_pains,
                },
            }
        )
    return signals


def run(full: bool = False) -> list[dict[str, Any]]:
    print("-> [Bot 1 v4 Wall-Killer] Auditing Short Head Keywords (Killing >=3/6 Locked Walls) + Proven iOS Gaps...")
    signals: list[dict[str, Any]] = []
    signals.extend(scan_play_broken_walls(keywords_per_run=18 if full else 12))
    signals.extend(scan_ios_proven_demand_gaps(max_hits_per_feed=4 if full else 3))
    print(f"   [store_clone_bot] Collected {len(signals)} Wall-Verified signals.")
    return signals
