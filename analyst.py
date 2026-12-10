"""Bot 5 (v3 Goldilocks 'Vùng Vàng'): Gemini AI Analyst + Dual Live Verification (Real User Demand AND Winnable Competition)."""

from __future__ import annotations

import datetime
import json
import re
import time
from typing import Any

from google import genai
from google.genai import types
from google_play_scraper import app as gp_app, search as gp_search

from bots.store_clone_bot import parse_play_release_months
from config import (
    ABANDONED_MONTHS_THRESHOLD,
    GEMINI_MODELS,
    MAX_HEALTHY_GIANT_INSTALLS,
    MIN_NICHE_TOP3_INSTALLS,
    YOUNG_APP_MAX_AGE_MONTHS,
    YOUNG_APP_MIN_INSTALLS,
    get_gemini_api_key,
)

SYSTEM_PROMPT = """Bạn là Chuyên gia Tăng trưởng App Android & WebApp Indie (tư duy giống AppMagic / SensorTower) chuyên săn các kèo **VÙNG VÀNG (Cầu Đã Lớn, Cung Đang Hở)** — ưu tiên ~70% Android App và ~30% WebApp / PWA cho cả Quốc tế (US/Global) lẫn Việt Nam (VN).

LUẬT THÉP VÙNG VÀNG (LOẠI BỎ CẢ 2 THÁI CỰC):
1. **LOẠI SA MẠC (ÍT NGƯỜI XÀI):** Không chọn các ngách quá bé/kỳ quặc chỉ có vài nghìn người tìm (như sổ chăm bonsai, nhật ký bánh mì, app ngách quá dị ở VN không ai cài). Ý tưởng PHẢI có bằng chứng **HÀNG TRĂM NGHÌN đến HÀNG TRIỆU người có nhu cầu lặp lại thường xuyên** (đo qua lượt tải thực tế 100K–15M, hàng nghìn đánh giá iOS, sao GitHub lớn, hoặc nhu cầu đời sống/công việc/cửa hàng hàng ngày).
2. **LOẠI ĐẠI DƯƠNG ĐỎ BÃO HÒA:** Không chọn các ngách đã bị các ông lớn 50M–500M tải thống trị tuyệt đối nếu không có app mới 2025–2026 đang bứt phá.
3. **ƯU TIÊN TUYỆT ĐỐI 5 DẠNG KÈO VÙNG VÀNG:**
   - `App Trẻ Bùng Nổ`: App mới phát hành 2025–2026 nhưng đã cán mốc 80K–10M lượt tải thật → Bằng chứng vàng: cực đông người xài VÀ người mới vẫn lên top dễ dàng!
   - `iOS Đông Khách -> Android`: App iOS đã được chứng minh bằng HÀNG NGHÌN lượt đánh giá thật (hoặc mới ra tăng tốc cực nhanh) nhưng chưa có bản Android hoặc bản Android bị chê `< 4.0★`.
   - `Đông Khách · Đối Thủ Yếu/Cũ`: Ngách có 200K–15M lượt tải thật nhưng app top đầu đang bị `< 4.0★` (quảng cáo bẩn, paywall cắt cổ, lag/lỗi) hoặc bỏ cập nhật >12 tháng.
   - `Bọc Tool Đông User`: Repo GitHub mới nổi >100★ (CLI/AI/Media/Self-hosted) bọc thành App Android / WebApp 1-chạm giải quyết nhu cầu đại chúng.
   - `Nhu Cầu Lớn Chưa Có App Ngon`: Bài hỏi tìm app nhận nhiều tương tác trên Reddit/HN hoặc cụm tìm kiếm volume lớn tại VN/US.

YÊU CẦU KỸ THUẬT:
- Mọi ý tưởng PHẢI gắn đúng `source_signal_id` và `source_url` thật từ dữ liệu đầu vào.
- Trường `play_check_keyword`: PHẢI là **2–4 từ khóa ASO chính xác nhất** người dùng sẽ gõ trên Google Play (tiếng Việt cho thị trường VN, tiếng Anh cho US/Global). Bot sẽ dùng từ khóa này để **đo TỔNG CẦU (tổng lượt tải Top 3) và kiểm tra có App Trẻ 2025–2026 hay không!**
- Viết bằng tiếng Việt sắc sảo, thực tế, tập trung vào **cách kiếm tiền thật (AdMob eCPM / IAP / Subscription)** và **MVP 7–14 ngày**.

CHẤM ĐIỂM 5 TRỤC (/20 mỗi trục):
- `score_pain`: Độ đau & tần suất dùng lại (dùng hằng ngày/tuần được điểm cao hơn dùng 1 lần/năm).
- `score_money`: Quy mô người dùng thực tế × khả năng ra tiền (US eCPM/IAP cao hơn, hoặc VN nhu cầu shop/tài xế/công việc sẵn sàng trả tiền).
- `score_mvp`: Khả năng 1 người làm xong MVP mượt trong 7–14 ngày (offline/local-first hoặc API nhẹ).
- `score_competition`: Cửa vào ASO/SEO (cao nếu có App Trẻ mới lên Top, đối thủ `< 4.0★`, bỏ hoang, hoặc thiếu bản Android).
- `score_clone`: Độ rõ ràng của chiến lược Clone & Cải tiến để hút khách từ đối thủ ngay.

ĐẦU RA: Duy nhất 1 JSON array gồm 5–8 ý tưởng Vùng Vàng chất lượng nhất trong lô:
{
  "title": "Tên ý tưởng ngắn gọn, sắc nét",
  "tagline": "1 câu giá trị cốt lõi & điểm ăn tiền",
  "platform": "'Android App' | 'iOS -> Android Port' | 'WebApp / PWA' | 'Android + Web'",
  "opportunity_type": "'App Trẻ Bùng Nổ' | 'iOS Đông Khách -> Android' | 'Đông Khách · Đối Thủ Yếu/Cũ' | 'Bọc Tool Đông User' | 'Nhu Cầu Lớn Mới'",
  "market": "'Global (US)' | 'Việt Nam' | 'Global + VN'",
  "source_signal_id": "ID chính xác của tín hiệu gốc",
  "source_url": "URL gốc chính xác",
  "play_check_keyword": "2-4 từ khóa chính xác để bot đo tổng cầu & đối thủ trên Google Play",
  "pain_summary": "Tại sao đông người cần dùng lặp lại và app hiện tại đang làm khách bực mình ở đâu (2-3 câu)",
  "customer_quotes": ["Trích dẫn ngắn thực tế từ review/nguồn (1-3 câu)"],
  "clone_strategy": "Chiến lược làm mượt hơn/rẻ hơn/đúng trọng tâm hơn để kéo khách từ app đối thủ",
  "mvp_features": ["Tính năng MVP 1", "Tính năng MVP 2", "Tính năng MVP 3", "Tính năng MVP 4"],
  "monetization_model": "Cách kiếm tiền cụ thể (AdMob + IAP mua đứt / Pro subscription)",
  "tech_stack": "Tech stack gọn nhẹ cho solo dev",
  "aso_seo_keywords": ["từ khóa 1", "từ khóa 2", "từ khóa 3", "từ khóa 4"],
  "risks": "1-2 rủi ro lớn nhất & cách né",
  "score_pain": 17,
  "score_money": 17,
  "score_mvp": 17,
  "score_competition": 17,
  "score_clone": 17
}
"""


def _extract_json_array(text: str) -> list[dict[str, Any]]:
    raw = text.strip()
    if raw.startswith("```"):
        raw = re.sub(r"^```(?:json)?\s*", "", raw)
        raw = re.sub(r"\s*```$", "", raw)
    try:
        parsed = json.loads(raw)
        if isinstance(parsed, list):
            return parsed
        if isinstance(parsed, dict) and "ideas" in parsed and isinstance(parsed["ideas"], list):
            return parsed["ideas"]
    except json.JSONDecodeError:
        pass
    m = re.search(r"\[.*\]", raw, flags=re.DOTALL)
    if m:
        try:
            parsed = json.loads(m.group(0))
            if isinstance(parsed, list):
                return parsed
        except json.JSONDecodeError:
            pass
    return []


def _fmt_installs(n: int) -> str:
    if n >= 1_000_000:
        return f"{n / 1_000_000:.1f}M"
    if n >= 1_000:
        return f"{n // 1_000}K"
    return str(n)


def _months_since_ts(ts: int | float | None) -> float:
    if not ts:
        return 0.0
    now = datetime.datetime.now(datetime.timezone.utc).timestamp()
    return round(max(0.0, (now - float(ts)) / (30.4 * 86400)), 1)


def verify_play_store_goldilocks(idea: dict[str, Any], check_kw: str) -> None:
    """Dual Live Check on Google Play: verifies BOTH Real Market Demand (>=180K) AND Winnable Entry (Young Breakout / Weak / Abandoned / iOS Gap)."""
    platform = idea.get("platform", "")
    if platform == "WebApp / PWA":
        idea["competition_level"] = "WebApp / Tool Đông User"
        idea["competition_proof"] = f"Định hướng WebApp/PWA ăn traffic SEO hoặc Micro-SaaS (từ khóa mục tiêu: '{check_kw}')."
        return

    kw = (check_kw or "").strip()
    if not kw and idea.get("aso_seo_keywords"):
        kw = idea["aso_seo_keywords"][0]
    if not kw:
        kw = idea.get("title", "").split("—")[0].strip()

    is_vn = "việt" in (idea.get("market") or "").lower() or "vn" in (idea.get("market") or "").lower()
    lang, country = ("vi", "vn") if is_vn else ("en", "us")

    try:
        hits = gp_search(kw, lang=lang, country=country, n_hits=5)
    except Exception as e:
        idea["competition_level"] = "Chưa kiểm chứng"
        idea["competition_proof"] = f"Không tra cứu được Play Store cho '{kw}': {e}"
        return

    inspected = []
    for h in (hits or [])[:4]:
        app_id = h.get("appId")
        if not app_id:
            continue
        try:
            d = gp_app(app_id, lang=lang, country=country)
            time.sleep(0.2)
            inspected.append(
                {
                    "title": (d.get("title") or h.get("title") or "")[:28],
                    "installs": int(d.get("realInstalls") or 0),
                    "score": round(float(d.get("score") or 0), 2),
                    "months_upd": _months_since_ts(d.get("updated")),
                    "age_months": parse_play_release_months(d.get("released")),
                    "released": d.get("released") or "N/A",
                    "last_updated": d.get("lastUpdatedOn") or "N/A",
                }
            )
        except Exception:
            continue

    top3 = inspected[:3]
    total_top3_demand = sum(x["installs"] for x in top3)
    young_apps = [
        x for x in inspected
        if x["age_months"] is not None
        and x["age_months"] <= YOUNG_APP_MAX_AGE_MONTHS
        and x["installs"] >= YOUNG_APP_MIN_INSTALLS
    ]
    abandoned_big = [
        x for x in inspected
        if x["installs"] >= 80_000 and x["months_upd"] >= ABANDONED_MONTHS_THRESHOLD
    ]
    weak_big = [
        x for x in inspected
        if x["installs"] >= 100_000 and 0 < x["score"] < 4.1
    ]
    healthy_giants = sum(
        1 for x in top3
        if x["installs"] >= MAX_HEALTHY_GIANT_INSTALLS and x["score"] >= 4.4 and x["months_upd"] < 12
    )

    snap = " · ".join(
        f"{x['title']} ({_fmt_installs(x['installs'])}, {x['score']}★, ra {x['released']})"
        for x in top3
    )

    # Verdict logic: Demand AND Winnability BOTH required for "Vùng Vàng"!
    if idea.get("opportunity_type") == "iOS Đông Khách -> Android":
        idea["competition_level"] = "Vùng Vàng (iOS đông khách -> Android)"
        idea["competition_proof"] = (
            f"Cầu iOS đã kiểm chứng bằng lượng đánh giá thật. Play ({country.upper()}) '{kw}' "
            f"(tổng Top 3: {_fmt_installs(total_top3_demand)}): [{snap or 'Chưa có app khớp'}]."
        )
        idea["score_competition"] = max(idea["score_competition"], 17)
        idea["score_money"] = max(idea["score_money"], 16)
    elif young_apps:
        y = max(young_apps, key=lambda a: a["installs"])
        idea["competition_level"] = "Vùng Vàng (App trẻ bùng nổ)"
        idea["competition_proof"] = (
            f"CẦU LỚN + NGƯỜI MỚI LÊN TOP ĐƯỢC — Tổng Top 3 ({country.upper()} '{kw}'): {_fmt_installs(total_top3_demand)} tải. "
            f"App mới '{y['title']}' (ra {y['released']}) đã đạt {_fmt_installs(y['installs'])} tải! Top 3: [{snap}]."
        )
        idea["score_competition"] = max(idea["score_competition"], 18)
        idea["score_money"] = max(idea["score_money"], 17)
    elif total_top3_demand < MIN_NICHE_TOP3_INSTALLS:
        # GHOST TOWN PENALTY!
        idea["competition_level"] = "Sa mạc (Ít người xài)"
        idea["competition_proof"] = (
            f"CẢNH BÁO ÍT NGƯỜI XÀI — Tổng Top 3 Play ({country.upper()}) '{kw}' chỉ đạt "
            f"{_fmt_installs(total_top3_demand)} lượt tải (<180K): [{snap or 'Không có dữ liệu'}]."
        )
        idea["score_money"] = min(idea["score_money"], 10)
        idea["score_pain"] = min(idea["score_pain"], 13)
    elif healthy_giants >= 2:
        # RED OCEAN PENALTY!
        idea["competition_level"] = "Đại dương đỏ (Quá đông ông lớn)"
        idea["competition_proof"] = (
            f"CẢNH BÁO BÃO HÒA — Play ({country.upper()}) '{kw}' có {healthy_giants} ông lớn ≥25M tải (tổng {_fmt_installs(total_top3_demand)}), "
            f"không có app trẻ bứt phá: [{snap}]."
        )
        idea["score_competition"] = min(idea["score_competition"], 8)
    elif abandoned_big or weak_big:
        reason = (
            f"có app đông khách bị bỏ hoang >12 tháng"
            if abandoned_big
            else f"có app đông khách rating thấp (<4.1★)"
        )
        idea["competition_level"] = "Vùng Vàng (Đông khách · Đối thủ yếu/cũ)"
        idea["competition_proof"] = (
            f"Tổng cầu Top 3 ({country.upper()} '{kw}'): {_fmt_installs(total_top3_demand)} tải thật & {reason}: [{snap}]."
        )
        idea["score_competition"] = max(idea["score_competition"], 17)
        idea["score_money"] = max(idea["score_money"], 16)
    else:
        idea["competition_level"] = "Vùng Vàng (Cầu tốt · Cạnh tranh vừa)"
        idea["competition_proof"] = (
            f"Tổng cầu Top 3 ({country.upper()} '{kw}'): {_fmt_installs(total_top3_demand)} tải thật, chưa bị độc quyền >25M: [{snap}]."
        )
        idea["score_competition"] = min(max(idea["score_competition"], 14), 16)

    idea["score_total"] = (
        idea["score_pain"]
        + idea["score_money"]
        + idea["score_mvp"]
        + idea["score_competition"]
        + idea["score_clone"]
    )


def _format_signal_for_prompt(sig: dict[str, Any]) -> dict[str, Any]:
    return {
        "id": sig["id"],
        "bot": sig["source_bot"],
        "source": sig["source_name"],
        "type": sig["signal_type"],
        "market": sig["market"],
        "platform_hint": sig["platform_hint"],
        "title": sig["title"],
        "summary": sig["summary"][:950],
        "url": sig["url"],
        "engagement": sig["engagement_score"],
    }


def _call_gemini_batch(
    client: genai.Client, batch: list[dict[str, Any]], max_ideas_batch: int = 7
) -> list[dict[str, Any]]:
    payload = [_format_signal_for_prompt(s) for s in batch]
    user_prompt = (
        f"Dưới đây là {len(payload)} tín hiệu mới thu thập.\n"
        f"Hãy chọn lọc tối đa {max_ideas_batch} ý tưởng **VÙNG VÀNG** có **LƯỢNG NGƯỜI XÀI THẬT ĐÔNG** "
        "(tránh tuyệt đối các ngách sa mạc ít người dùng) NHƯNG vẫn có cửa chen chân cho solo dev "
        "(App trẻ 2025–2026 đang bùng nổ, iOS đông rating thật thiếu/yếu Android, đối thủ đông khách nhưng <4★/bỏ hoang, "
        "hoặc tool GitHub >100★/WebApp hữu ích hằng ngày).\n"
        "Trả về DUY NHẤT một JSON array hợp lệ.\n\n"
        + json.dumps(payload, ensure_ascii=False, indent=1)
    )

    last_err: Exception | None = None
    for model_name in GEMINI_MODELS:
        for attempt in range(2):
            try:
                resp = client.models.generate_content(
                    model=model_name,
                    contents=user_prompt,
                    config=types.GenerateContentConfig(
                        system_instruction=SYSTEM_PROMPT,
                        temperature=0.35,
                        response_mime_type="application/json",
                    ),
                )
                text = resp.text or ""
                items = _extract_json_array(text)
                if items:
                    print(f"   [analyst] Model '{model_name}' synthesized {len(items)} Goldilocks ideas.")
                    return items
            except Exception as e:
                last_err = e
                err_str = str(e)
                print(f"   [analyst] Model '{model_name}' attempt {attempt + 1} error: {err_str[:120]}")
                if "429" in err_str or "503" in err_str:
                    time.sleep(3)
                else:
                    break
    if last_err:
        print(f"   [analyst] All Gemini models failed for batch: {last_err}")
    return []


def _normalize_idea(raw_idea: dict[str, Any], signal_map: dict[str, dict[str, Any]]) -> tuple[dict[str, Any] | None, str]:
    title = str(raw_idea.get("title") or "").strip()
    if not title:
        return None, ""

    sig_id = str(raw_idea.get("source_signal_id") or "").strip()
    sig = signal_map.get(sig_id)
    if not sig and raw_idea.get("source_url"):
        for s in signal_map.values():
            if s.get("url") and s["url"] == raw_idea.get("source_url"):
                sig = s
                sig_id = s["id"]
                break

    def _clamp(val: Any, default: int = 15) -> int:
        try:
            return max(0, min(20, int(round(float(val)))))
        except Exception:
            return default

    sp = _clamp(raw_idea.get("score_pain"), 15)
    sm = _clamp(raw_idea.get("score_money"), 15)
    sv = _clamp(raw_idea.get("score_mvp"), 15)
    sc = _clamp(raw_idea.get("score_competition"), 15)
    sl = _clamp(raw_idea.get("score_clone"), 15)

    platform_raw = str(raw_idea.get("platform") or "Android App").strip()
    if "port" in platform_raw.lower():
        platform = "iOS -> Android Port"
    elif "android + web" in platform_raw.lower() or "cross" in platform_raw.lower():
        platform = "Android + Web"
    elif "web" in platform_raw.lower() or "pwa" in platform_raw.lower() or "saas" in platform_raw.lower():
        platform = "WebApp / PWA"
    else:
        platform = "Android App"

    def _as_str_list(v: Any) -> list[str]:
        if isinstance(v, list):
            return [str(x).strip() for x in v if str(x).strip()][:8]
        if isinstance(v, str) and v.strip():
            return [v.strip()]
        return []

    check_kw = str(raw_idea.get("play_check_keyword") or "").strip()
    idea = {
        "title": title,
        "tagline": str(raw_idea.get("tagline") or "").strip(),
        "platform": platform,
        "opportunity_type": str(raw_idea.get("opportunity_type") or "Đông Khách · Đối Thủ Yếu/Cũ").strip(),
        "market": str(raw_idea.get("market") or (sig["market"] if sig else "Global + VN")).strip(),
        "source_bot": sig["source_bot"] if sig else "store_clone_bot",
        "source_name": sig["source_name"] if sig else "Multi-source",
        "source_url": str(raw_idea.get("source_url") or (sig["url"] if sig else "")).strip(),
        "source_signal_ids": [sig_id] if sig_id else [],
        "pain_summary": str(raw_idea.get("pain_summary") or "").strip(),
        "customer_quotes": _as_str_list(raw_idea.get("customer_quotes")),
        "clone_strategy": str(raw_idea.get("clone_strategy") or "").strip(),
        "mvp_features": _as_str_list(raw_idea.get("mvp_features")),
        "monetization_model": str(raw_idea.get("monetization_model") or "").strip(),
        "tech_stack": str(raw_idea.get("tech_stack") or "").strip(),
        "aso_seo_keywords": _as_str_list(raw_idea.get("aso_seo_keywords")),
        "risks": str(raw_idea.get("risks") or "").strip(),
        "competition_level": "Chưa kiểm chứng",
        "competition_proof": "",
        "score_pain": sp,
        "score_money": sm,
        "score_mvp": sv,
        "score_competition": sc,
        "score_clone": sl,
        "score_total": sp + sm + sv + sc + sl,
    }
    return idea, check_kw


def _interleave_by_bot(signals: list[dict[str, Any]], max_total: int) -> list[dict[str, Any]]:
    buckets: dict[str, list[dict[str, Any]]] = {}
    for s in signals:
        buckets.setdefault(s["source_bot"], []).append(s)

    bot_order = [
        "store_clone_bot",
        "launch_wrapper_bot",
        "pain_hunter_bot",
        "demand_radar_bot",
    ]
    for b in buckets:
        if b not in bot_order:
            bot_order.append(b)

    result: list[dict[str, Any]] = []
    weights = {"store_clone_bot": 3, "launch_wrapper_bot": 2, "pain_hunter_bot": 1, "demand_radar_bot": 1}

    while len(result) < max_total:
        added = False
        for b in bot_order:
            items = buckets.get(b, [])
            take = weights.get(b, 1)
            for _ in range(take):
                if items and len(result) < max_total:
                    result.append(items.pop(0))
                    added = True
        if not added:
            break
    return result


def analyze_signals(
    signals: list[dict[str, Any]],
    max_signals: int = 56,
    batch_size: int = 18,
    max_ideas_per_batch: int = 7,
) -> tuple[list[dict[str, Any]], list[str]]:
    if not signals:
        return [], []

    api_key = get_gemini_api_key()
    if not api_key:
        print("[analyst] WARNING: No GEMINI_API_KEY found! Skipping AI synthesis.")
        return [], []

    selected = _interleave_by_bot(signals, max_total=max_signals)
    signal_map = {s["id"]: s for s in selected}
    client = genai.Client(api_key=api_key)

    all_ideas: list[dict[str, Any]] = []
    processed_ids: list[str] = []

    print(
        f"-> [Bot 5 v3 Goldilocks] Analyzing {len(selected)} signals via Gemini + Dual Demand/Competition Check..."
    )
    for start in range(0, len(selected), batch_size):
        batch = selected[start : start + batch_size]
        raw_ideas = _call_gemini_batch(client, batch, max_ideas_batch=max_ideas_per_batch)
        if raw_ideas:
            processed_ids.extend([s["id"] for s in batch])
            for ri in raw_ideas:
                norm, check_kw = _normalize_idea(ri, signal_map)
                if norm:
                    verify_play_store_goldilocks(norm, check_kw)
                    all_ideas.append(norm)
        time.sleep(1.2)

    all_ideas.sort(key=lambda x: x["score_total"], reverse=True)
    print(f"   [idea_analyst_bot] Verified & scored {len(all_ideas)} Goldilocks Idea Cards.")
    return all_ideas, processed_ids
