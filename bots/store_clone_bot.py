"""Bot 1 (v3 Goldilocks): Rising Young Apps (2025-2026 >=80K installs) + Proven-Demand iOS Ports (iTunes Lookup userRatingCount) + High-Demand Weak/Abandoned Play Leaders."""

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
    IOS_BREAKOUT_MAX_MONTHS,
    IOS_BREAKOUT_MIN_RATINGS,
    IOS_MIN_PROVEN_RATINGS,
    MAX_HEALTHY_GIANT_INSTALLS,
    MIN_NICHE_TOP3_INSTALLS,
    PAIN_REVIEW_TERMS,
    PLAY_STORE_GOLDILOCKS_NICHES,
    SKIP_APP_KEYWORDS,
    USEFUL_IOS_GENRES,
    USER_AGENT,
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

    # Vietnamese format: '15 thg 10, 2025'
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


def _fmt_installs(n: int | None) -> str:
    if not n:
        return "0"
    if n >= 1_000_000:
        return f"{n / 1_000_000:.1f}M"
    if n >= 1_000:
        return f"{n // 1_000}K"
    return str(n)


def _batch_itunes_lookup(app_ids: list[str], country: str) -> dict[str, dict[str, Any]]:
    """Query Apple iTunes Lookup API in one call to get REAL userRatingCount & releaseDate (kills fake top-chart illusions!)."""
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
    """Find iOS apps with PROVEN MASS DEMAND (iTunes Lookup userRatingCount >= 500 or fast breakout) missing/weak on Android."""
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

        # Filter to useful non-giant genres first, then batch lookup REAL rating counts!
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

        # Always lookup in US too when VN has small rating count, to see true global user base
        lookup_local = _batch_itunes_lookup([c[1]["id"] for c in candidates], country=market)
        lookup_us = _batch_itunes_lookup([c[1]["id"] for c in candidates], country="us") if market != "US" else lookup_local

        found = 0
        checked = 0
        for rank, item, norm in candidates:
            if found >= max_hits_per_feed or checked >= 14:
                break
            info = lookup_local.get(item["id"]) or lookup_us.get(item["id"]) or {}
            info_us = lookup_us.get(item["id"]) or {}

            ratings_local = int(info.get("userRatingCount") or 0)
            ratings_us = int(info_us.get("userRatingCount") or 0)
            ratings_count = max(ratings_local, ratings_us)
            ios_score = round(float(info.get("averageUserRating") or info_us.get("averageUserRating") or 0), 2)
            release_date = (info.get("releaseDate") or info_us.get("releaseDate") or "")[:10]
            age_months = _months_since_iso(release_date) or 99.0
            price_fmt = info.get("formattedPrice") or item["price"]

            # STRICT PROVEN DEMAND GATE: Kill fake 3-rating illusions!
            is_proven_big = ratings_count >= IOS_MIN_PROVEN_RATINGS
            is_fast_breakout = age_months <= IOS_BREAKOUT_MAX_MONTHS and ratings_count >= IOS_BREAKOUT_MIN_RATINGS
            if not (is_proven_big or is_fast_breakout):
                continue

            seen_names.add(norm)
            checked += 1
            gp_check = _match_app_on_play(item["name"], country=market.lower())
            time.sleep(0.3)

            status = gp_check.get("status")
            android_score = gp_check.get("android_score", 5.0)
            months_old = gp_check.get("months_since_update") or 0

            if status == "missing_on_android":
                gap_note = (
                    f"CẦU ĐÃ CHỨNG MINH ({ratings_count:,} đánh giá thật trên iOS, {ios_score}★, phát hành {release_date}) "
                    f"NHƯNG CHƯA CÓ BẢN ANDROID CHÍNH CHỦ trên Google Play {market}!"
                )
                engagement = 97.0 if ratings_count >= 2000 else 92.0
                signal_type = "ios_proven_demand_gap"
            elif status == "exists" and ((0 < android_score < 3.95) or months_old >= ABANDONED_MONTHS_THRESHOLD):
                gap_note = (
                    f"CẦU LỚN ĐÃ CHỨNG MINH ({ratings_count:,} đánh giá iOS, {ios_score}★) "
                    f"NHƯNG bản Android ({gp_check.get('android_title')}) cực yếu/cũ: "
                    f"{android_score}★, cập nhật cuối {gp_check.get('last_updated') or 'N/A'}."
                )
                engagement = 93.0
                signal_type = "ios_proven_weak_android"
            else:
                continue

            found += 1
            price_tag = f" | {price_fmt}" if price_fmt and price_fmt.lower() != "free" else ""
            summary = (
                f"App iOS ĐÔNG KHÁCH THẬT #{rank} ({market} {chart_type}): {item['name']}{price_tag} "
                f"— {ratings_count:,} ratings ({ios_score}★), phát hành {release_date}. "
                f"Thể loại: {', '.join(item['genres'])}. {gap_note} "
                + (f"Mô tả: {item['description']}" if item["description"] else "")
            )
            signals.append(
                {
                    "source_bot": "store_clone_bot",
                    "source_name": f"App Store {market} Proven ({ratings_count:,}★)",
                    "signal_type": signal_type,
                    "market": market,
                    "platform_hint": "iOS->Android Port",
                    "title": f"[iOS {ratings_count:,} ratings{price_tag}] {item['name']} — {', '.join(item['genres'][:2])}",
                    "summary": summary.strip(),
                    "url": item["url"],
                    "engagement_score": engagement,
                    "metadata": {
                        "ios_rank": rank,
                        "ios_ratings_count": ratings_count,
                        "ios_score": ios_score,
                        "release_date": release_date,
                        "price": price_fmt,
                        "play_check": gp_check,
                    },
                }
            )
    return signals


def scan_play_goldilocks_niches(niches_per_run: int = 12) -> list[dict[str, Any]]:
    """Goldilocks ('Vùng Vàng') Play Store Scanner:
    - REJECTS Ghost Towns (Top 3 combined installs < 180K)
    - REJECTS Pure Red Oceans (>=3 healthy giants >=25M with no young breakout)
    - HUNTS: (1) Rising Young Apps (released 2025-2026 & already >=80K installs!)
             (2) High-Demand Abandoned Apps (>=100K installs, untouched >=12m)
             (3) High-Demand Weak Leaders (niche 200K-20M installs, major app <4.0★)
    """
    signals: list[dict[str, Any]] = []
    day_idx = datetime.datetime.now(datetime.timezone.utc).timetuple().tm_yday

    us_niches = [n for n in PLAY_STORE_GOLDILOCKS_NICHES if n[0] == "US"]
    vn_niches = [n for n in PLAY_STORE_GOLDILOCKS_NICHES if n[0] == "VN"]
    pick_us = max(3, (niches_per_run * 7) // 12)
    pick_vn = max(3, niches_per_run - pick_us)

    selected = []
    for i in range(min(pick_us, len(us_niches))):
        selected.append(us_niches[(day_idx * 2 + i) % len(us_niches)])
    for i in range(min(pick_vn, len(vn_niches))):
        selected.append(vn_niches[(day_idx * 2 + i) % len(vn_niches)])

    seen_app_ids: set[str] = set()

    for market, lang, country, query in selected:
        try:
            hits = gp_search(query, lang=lang, country=country, n_hits=8)
        except Exception as e:
            print(f"[store_clone_bot] Play search '{query}' error: {e}")
            continue

        inspected: list[dict[str, Any]] = []
        for h in (hits or [])[:6]:
            app_id = h.get("appId")
            title = h.get("title", "")
            if not app_id or _is_skipped_brand(title):
                continue
            try:
                detail = gp_app(app_id, lang=lang, country=country)
                time.sleep(0.22)
            except Exception:
                continue

            real_installs = int(detail.get("realInstalls") or 0)
            ratings_cnt = int(detail.get("ratings") or 0)
            score = round(float(detail.get("score") or 0), 2)
            months_since_upd = _months_since_ts(detail.get("updated")) or 0.0
            age_months = parse_play_release_months(detail.get("released"))
            released_str = detail.get("released") or "N/A"
            last_updated = detail.get("lastUpdatedOn") or "N/A"

            inspected.append(
                {
                    "app_id": app_id,
                    "title": detail.get("title") or title,
                    "real_installs": real_installs,
                    "ratings_cnt": ratings_cnt,
                    "score": score,
                    "months_since_upd": months_since_upd,
                    "age_months": age_months,
                    "released": released_str,
                    "last_updated": last_updated,
                    "summary": (detail.get("summary") or "")[:200],
                }
            )

        if not inspected:
            continue

        top3_demand = sum(sorted((x["real_installs"] for x in inspected), reverse=True)[:3])
        healthy_giants = sum(
            1 for x in inspected
            if x["real_installs"] >= MAX_HEALTHY_GIANT_INSTALLS and x["score"] >= 4.4 and x["months_since_upd"] < 12
        )

        # 1) Check for Rising Young Breakout Apps (2025-2026 released & already >= 80K installs!)
        young_breakouts = [
            x for x in inspected
            if x["age_months"] is not None
            and x["age_months"] <= YOUNG_APP_MAX_AGE_MONTHS
            and YOUNG_APP_MIN_INSTALLS <= x["real_installs"] <= 15_000_000
        ]
        # 2) Check for High-Demand Abandoned Apps (>= 80K installs & >= 12m untouched)
        abandoned_big = [
            x for x in inspected
            if x["real_installs"] >= 80_000 and x["months_since_upd"] >= ABANDONED_MONTHS_THRESHOLD
        ]
        # 3) Check for High-Demand Weak Leaders (>= 100K installs & rating < 4.1★)
        weak_big = [
            x for x in inspected
            if x["real_installs"] >= 100_000 and 0 < x["score"] < 4.15
        ]

        # GATE 1: Kill Ghost Towns!
        if top3_demand < MIN_NICHE_TOP3_INSTALLS and not young_breakouts:
            print(f"   [store_clone_bot] Skipped GHOST TOWN '{query}' (Top3 total only {_fmt_installs(top3_demand)}).")
            continue

        # GATE 2: Kill Pure Red Oceans (unless a young 2025-2026 app JUST broke in!)
        if healthy_giants >= 3 and not young_breakouts:
            print(f"   [store_clone_bot] Skipped RED OCEAN '{query}' ({healthy_giants} healthy giants >=25M).")
            continue

        chosen_targets: list[tuple[str, dict[str, Any]]] = []
        if young_breakouts:
            young_breakouts.sort(key=lambda x: x["real_installs"], reverse=True)
            chosen_targets.append(("rising_young_app", young_breakouts[0]))
        if abandoned_big and (not chosen_targets or abandoned_big[0]["app_id"] != chosen_targets[0][1]["app_id"]):
            abandoned_big.sort(key=lambda x: x["real_installs"], reverse=True)
            chosen_targets.append(("high_demand_abandoned", abandoned_big[0]))
        if not chosen_targets and weak_big:
            weak_big.sort(key=lambda x: x["score"])
            chosen_targets.append(("high_demand_weak_leader", weak_big[0]))
        if not chosen_targets:
            # Fallback to highest-demand mid-size app (<15M) in proven niche
            mids = [x for x in inspected if 100_000 <= x["real_installs"] <= 15_000_000]
            if mids:
                mids.sort(key=lambda x: (x["score"] or 5.0))
                chosen_targets.append(("high_demand_weak_leader", mids[0]))

        for sig_type, target in chosen_targets[:2]:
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
                time.sleep(0.22)

            if sig_type == "rising_young_app":
                headline = (
                    f"APP TRẺ BÙNG NỔ (Mới ra {target['released']} — {target['age_months']} tháng tuổi "
                    f"nhưng đã đạt {_fmt_installs(target['real_installs'])} lượt tải, {target['score']}★)!"
                )
                engagement = 98.0
                tag_prefix = f"APP TRẺ {_fmt_installs(target['real_installs'])}"
            elif sig_type == "high_demand_abandoned":
                headline = (
                    f"ĐÔNG KHÁCH NHƯNG BỊ BỎ HOANG ({_fmt_installs(target['real_installs'])} lượt tải, "
                    f"nhưng {target['months_since_upd']} tháng chưa update từ {target['last_updated']})!"
                )
                engagement = 94.0
                tag_prefix = f"BỎ HOANG {_fmt_installs(target['real_installs'])}"
            else:
                headline = (
                    f"ĐÔNG KHÁCH NHƯNG ĐỐI THỦ YẾU ({_fmt_installs(target['real_installs'])} lượt tải, "
                    f"rating chỉ {target['score']}★, khách chửi nhiều)!"
                )
                engagement = 90.0
                tag_prefix = f"ĐÔNG KHÁCH {_fmt_installs(target['real_installs'])} | {target['score']}★"

            top_pains = [k for k, _ in pain_counter.most_common(6)]
            quote_block = " | ".join(bad_reviews[:6]) if bad_reviews else "App mới tăng trưởng cực nhanh."
            comp_snap = ", ".join(
                f"{x['title'][:26]} ({_fmt_installs(x['real_installs'])}, {x['score']}★, ra {x['released']})"
                for x in inspected[:3]
            )

            summary = (
                f"Ngách VÙNG VÀNG ({market}): '{query}' — Tổng cầu Top 3: {_fmt_installs(top3_demand)} lượt tải thật. "
                f"{headline} App mục tiêu: {target['title']} ({target['summary']}). "
                f"Top 3 thực tế trên Play Store: [{comp_snap}]. "
                f"Lỗi khách phàn nàn nhiều nhất: {', '.join(top_pains) or 'tối ưu UX/giá'}. "
                f"Review 1-2★ mới nhất: {quote_block}"
            )
            signals.append(
                {
                    "source_bot": "store_clone_bot",
                    "source_name": f"Play Vùng Vàng ({market})",
                    "signal_type": sig_type,
                    "market": market,
                    "platform_hint": "Android",
                    "title": f"[{tag_prefix} | {market}] {target['title']} — {query}",
                    "summary": summary,
                    "url": f"https://play.google.com/store/apps/details?id={app_id}",
                    "engagement_score": engagement,
                    "metadata": {
                        "app_id": app_id,
                        "niche_query": query,
                        "real_installs": target["real_installs"],
                        "top3_demand": top3_demand,
                        "released": target["released"],
                        "age_months": target["age_months"],
                        "months_since_upd": target["months_since_upd"],
                        "rating": target["score"],
                        "top_pain_terms": top_pains,
                    },
                }
            )
    return signals


def run(full: bool = False) -> list[dict[str, Any]]:
    print("-> [Bot 1 v3 Goldilocks] Hunting Rising Young Apps (2025-2026) + Proven-Demand iOS Ports + Weak High-Demand Leaders...")
    signals: list[dict[str, Any]] = []
    signals.extend(scan_ios_proven_demand_gaps(max_hits_per_feed=4 if full else 3))
    signals.extend(scan_play_goldilocks_niches(niches_per_run=18 if full else 12))
    print(f"   [store_clone_bot] Collected {len(signals)} proven-demand Goldilocks signals.")
    return signals
