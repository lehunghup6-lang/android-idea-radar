"""Bot 6 (v4 Wall-Killer Analyst): Gemini AI Synthesizer + Strict Top-6 Head-Keyword Wall Verifier."""

from __future__ import annotations

import json
import re
import time
from typing import Any

from google import genai
from google.genai import types

from bots.store_clone_bot import audit_play_screen1_wall, fmt_installs
from config import (
    GEMINI_MODELS,
    MIN_TOP6_DEMAND_US,
    MIN_TOP6_DEMAND_VN,
    get_gemini_api_key,
)

SYSTEM_PROMPT = """Bạn là Chuyên gia Product Strategist thực chiến (ưu tiên Android App khi Tường Top 6 CH Play thực sự yếu, kết hợp Chrome Extension & WebApp công cụ SEO/Micro-SaaS nơi không bị 6 studio 4.8★ chắn đường).

LUẬT THÉP v4 — CHỐNG ẢO TƯỞNG CẠNH TRANH:
1. **KHÔNG CHỌN CÁC NGÁCH ĐÃ BỊ "TƯỜNG ĐẶC" TRÊN CH PLAY:** Tuyệt đối bỏ qua các ngách mà gõ 2 từ lên CH Play đã thấy 4–6 app `4.6★–4.9★` hàng triệu lượt tải (như ảnh thẻ, ôn thi GPLX, quét PDF thường, ghi âm thường, sổ thu chi thường).
2. **CHỈ CHỌN 5 DẠNG CƠ HỘI THẮNG ĐƯỢC THẬT:**
   - `Tường Play Yếu (<2/6 ≥4.5★)`: Từ khóa gốc 2–3 từ có cầu rất lớn (`≥200K–50M` tải) NHƯNG màn hình đầu Top 6 có rất ít app đạt 4.5★ (toàn 3.5★–4.3★, bị chửi lag/quảng cáo bẩn/bỏ hoang).
   - `iOS Đông Khách -> Android`: App iOS đã kiểm chứng bằng hàng nghìn đánh giá thật (`userRatingCount`), bản Android cực tệ (`<3.9★`) hoặc chưa có.
   - `Chrome Extension`: Tiện ích trình duyệt (Shopee, TikTok Shop, Facebook, YouTube, Sheets, PDF, ChatGPT...) trên Chrome Web Store nơi Top đầu chỉ có vài chục đến vài trăm ratings và nhiều cái dưới 4.4★ — làm 3–7 ngày, cực dễ lên Top!
   - `WebApp / Tool SEO`: Công cụ dùng trực tiếp trên trình duyệt không cần cài app (tính điểm GPA, tính thuế/lương, tra cứu, nén/chuyển file, tóm tắt AI...) ăn traffic tìm kiếm Google hoặc Micro-SaaS thu phí.
   - `Bọc Tool / Nhu Cầu Mới`: Repo GitHub >100★ mới nổi hoặc nhu cầu cộng đồng (Reddit Tasker/Shortcuts/Selfhosted) chưa có app thương mại tử tế.

YÊU CẦU BẮT BUỘC VỀ `head_keyword`:
- `head_keyword` PHẢI là **từ khóa gốc NGẮN NHẤT (ĐÚNG 2–3 từ)** mà người dùng phổ thông thực sự gõ lên ô tìm kiếm CH Play (ví dụ: `"dịch màn hình"`, `"phạt nguội"`, `"tính lương"`, `"in bill"`, `"screen translator"`, `"obd2 scanner"`, `"tv remote"`).
- **TUYỆT ĐỐI KHÔNG** viết từ khóa dài 5–6 từ để né đối thủ! Bot sẽ dùng chính `head_keyword` ngắn này để soi **Top 6 màn hình đầu CH Play** — nếu có `≥ 3/6` app `≥ 4.5★ (≥50K tải)` là bot tự động ĐÁNH RỚT (`Tường đặc`) ngay!

CHẤM ĐIỂM 5 TRỤC (/20 mỗi trục):
- `score_pain`: Độ đau & tần suất dùng lại hằng ngày/tuần.
- `score_money`: Lượng user thật × khả năng thu tiền (AdMob/IAP/SaaS/Affiliate/B2B shop).
- `score_mvp`: Solo dev làm xong MVP trong 5–14 ngày.
- `score_competition`: Cửa vào thật sự (rất cao nếu Tường Top 6 ≤ 1/6, hoặc là Chrome Extension / WebApp SEO ít cạnh tranh).
- `score_clone`: Độ rõ ràng của tính năng khác biệt để thắng ngay.

ĐẦU RA: Duy nhất JSON array gồm 5–8 ý tưởng xuất sắc nhất trong lô (cân bằng giữa Android Tường Yếu, Chrome Extension & WebApp/PWA, cả VN lẫn Global):
{
  "title": "Tên ý tưởng ngắn gọn, sắc nét",
  "tagline": "1 câu giá trị cốt lõi & lý do dễ ăn thị phần",
  "platform": "'Android App' | 'iOS -> Android Port' | 'Chrome Extension' | 'WebApp / PWA' | 'Android + Web'",
  "opportunity_type": "'Tường Play Yếu' | 'iOS Đông Khách -> Android' | 'Chrome Extension' | 'WebApp SEO / SaaS' | 'Bọc Tool / Nhu Cầu Mới'",
  "market": "'Global (US)' | 'Việt Nam' | 'Global + VN'",
  "source_signal_id": "ID chính xác của tín hiệu gốc",
  "source_url": "URL gốc chính xác",
  "head_keyword": "ĐÚNG 2-3 từ khóa gốc ngắn nhất người dùng gõ trên CH Play / Google / Chrome Store",
  "pain_summary": "Phân tích rõ tại sao đông người dùng & điểm yếu chết người của đối thủ hiện tại (2-3 câu)",
  "customer_quotes": ["Trích dẫn ngắn thực tế từ nguồn/review (1-3 câu)"],
  "clone_strategy": "Cách làm tốt hơn & cách kéo người dùng (ASO / Chrome Store / SEO / TikTok-FB Group)",
  "mvp_features": ["Tính năng MVP 1", "Tính năng MVP 2", "Tính năng MVP 3", "Tính năng MVP 4"],
  "monetization_model": "Cách thu tiền cụ thể",
  "tech_stack": "Tech stack tối giản cho 1 người",
  "aso_seo_keywords": ["từ khóa 1", "từ khóa 2", "từ khóa 3", "từ khóa 4"],
  "risks": "1-2 rủi ro lớn nhất & cách né",
  "score_pain": 17,
  "score_money": 17,
  "score_mvp": 18,
  "score_competition": 18,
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


def verify_idea_wall_v4(idea: dict[str, Any], head_kw: str, source_sig: dict[str, Any] | None) -> None:
    """Brutally honest v4 verification:
    - For Chrome Extension -> Chrome Web Store low-wall track
    - For WebApp / PWA -> WebApp SEO / Micro-SaaS track
    - For Android / iOS Port / Android+Web -> LIVE TOP-6 SCREEN-1 WALL CHECK on short 2-3 word head_keyword!
      >=3/6 apps >=4.5* (>=50K) => KILLED AS 'Tường đặc' (penalized heavily so it NEVER pollutes top picks!)
    """
    platform = idea.get("platform", "")
    kw = (head_kw or "").strip()
    # Keep head_keyword genuinely short (max 4 words) so we never dodge the real Screen-1 wall!
    words = kw.split()
    if len(words) > 4:
        kw = " ".join(words[:3])
    if not kw and idea.get("aso_seo_keywords"):
        kw = " ".join(idea["aso_seo_keywords"][0].split()[:3])
    if not kw:
        kw = " ".join(idea.get("title", "").split("—")[0].split()[:3])

    if platform == "Chrome Extension":
        meta = (source_sig or {}).get("metadata") or {}
        if meta.get("total_ratings"):
            idea["competition_level"] = f"Chrome Ext (Tường {meta.get('strong_ext_count', 0)}/6)"
            idea["competition_proof"] = (
                f"Chrome Web Store '{meta.get('query', kw)}': {meta['total_ratings']:,} đánh giá, "
                f"chỉ {meta.get('strong_ext_count', 0)}/6 extension mạnh ≥4.6★ → Dễ lên Top hơn CH Play rất nhiều."
            )
            idea["score_competition"] = max(idea["score_competition"], 18)
        else:
            idea["competition_level"] = "Chrome Extension (Cửa rộng)"
            idea["competition_proof"] = f"Tiện ích trình duyệt nhắm từ khóa '{kw}' — tránh hoàn toàn bức tường studio trên Google Play."
        idea["score_total"] = idea["score_pain"] + idea["score_money"] + idea["score_mvp"] + idea["score_competition"] + idea["score_clone"]
        return

    if platform == "WebApp / PWA":
        idea["competition_level"] = "WebApp SEO / Micro-SaaS"
        idea["competition_proof"] = f"Chạy thẳng trên trình duyệt (từ khóa Google SEO: '{kw}'), không cần thuyết phục người dùng tải app trên CH Play."
        idea["score_total"] = idea["score_pain"] + idea["score_money"] + idea["score_mvp"] + idea["score_competition"] + idea["score_clone"]
        return

    # Android / iOS->Android / Android+Web: Run LIVE Top-6 Screen-1 Wall Audit!
    is_vn = "việt" in (idea.get("market") or "").lower() or "vn" in (idea.get("market") or "").lower()
    lang, country = ("vi", "vn") if is_vn else ("en", "us")
    min_demand = MIN_TOP6_DEMAND_VN if is_vn else MIN_TOP6_DEMAND_US

    audit = audit_play_screen1_wall(kw, lang=lang, country=country)
    if not audit.get("ok"):
        idea["competition_level"] = "Chưa kiểm chứng"
        idea["competition_proof"] = f"Không kiểm chứng được Top 6 cho '{kw}': {audit.get('error', '')}"
        return

    w_cnt = audit["strong_wall_count"]
    total_chk = audit["total_checked"]
    demand = audit["top6_demand"]
    avg_sc = audit["avg_score"]
    snap = audit["snapshot"]

    # BRUTAL WALL-KILLER!
    if audit["is_locked_wall"]:
        idea["competition_level"] = f"Tường đặc ({w_cnt}/{total_chk} app ≥4.5★)"
        idea["competition_proof"] = (
            f"LOẠI / CẢNH BÁO TƯỜNG ĐẶC — Gõ '{kw}' ({country.upper()}) gặp ngay {w_cnt}/{total_chk} app "
            f"đạt ≥4.5★ (≥50K tải), TB {avg_sc}★ (Tổng cầu {fmt_installs(demand)}): [{snap}]."
        )
        idea["score_competition"] = min(idea["score_competition"], 5)
        idea["score_clone"] = min(idea["score_clone"], 11)
    elif demand < min_demand and idea.get("opportunity_type") != "iOS Đông Khách -> Android":
        idea["competition_level"] = f"Ít người tìm ({fmt_installs(demand)} tải)"
        idea["competition_proof"] = (
            f"Tường Top 6 nhẹ ({w_cnt}/{total_chk} ≥4.5★) nhưng tổng cầu '{kw}' ({country.upper()}) chỉ "
            f"{fmt_installs(demand)} tải — chỉ nên làm nếu kéo khách chủ động qua TikTok/FB Group: [{snap}]."
        )
        idea["score_money"] = min(idea["score_money"], 12)
    elif w_cnt <= 1:
        idea["competition_level"] = f"Khe hở thật (Tường {w_cnt}/{total_chk} ≥4.5★)"
        idea["competition_proof"] = (
            f"XÁC MINH TƯỜNG YẾU — Gõ '{kw}' ({country.upper()}) chỉ có {w_cnt}/{total_chk} app đạt ≥4.5★ (TB {avg_sc}★), "
            f"tổng cầu Top 6 đạt {fmt_installs(demand)} tải: [{snap}]."
        )
        idea["score_competition"] = max(idea["score_competition"], 18)
        idea["score_money"] = max(idea["score_money"], 17)
    else:
        # w_cnt == 2
        idea["competition_level"] = f"Cửa mở vừa (Tường {w_cnt}/{total_chk} ≥4.5★)"
        idea["competition_proof"] = (
            f"Gõ '{kw}' ({country.upper()}): {w_cnt}/{total_chk} app ≥4.5★ (TB {avg_sc}★), "
            f"tổng cầu Top 6 đạt {fmt_installs(demand)} tải: [{snap}]."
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
    client: genai.Client, batch: list[dict[str, Any]], max_ideas_batch: int = 7, preferred_models: list[str] | None = None
) -> tuple[list[dict[str, Any]], str | None]:
    payload = [_format_signal_for_prompt(s) for s in batch]
    user_prompt = (
        f"Dưới đây là {len(payload)} tín hiệu mới thu thập từ 5 bot (Play Tường Yếu, iOS Đông Khách, Chrome Web Store, GitHub >100★, Reddit & Google Web SEO).\n"
        f"Chọn lọc tối đa {max_ideas_batch} ý tưởng THẬT SỰ CÓ CỬA THẮNG (cân bằng Android Tường Yếu + Chrome Extension + WebApp công cụ SEO).\n"
        "NHỚ BẮT BUỘC: `head_keyword` phải là 2–3 từ khóa ngắn đúng cách người dùng gõ thật (KHÔNG né từ khóa gốc!).\n"
        "Trả về DUY NHẤT một JSON array hợp lệ.\n\n"
        + json.dumps(payload, ensure_ascii=False, indent=1)
    )

    last_err: Exception | None = None
    models_to_try = preferred_models or list(GEMINI_MODELS)
    for model_name in models_to_try:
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
                print(f"   [analyst] Model '{model_name}' synthesized {len(items)} v4 ideas.")
                return items, model_name
        except Exception as e:
            last_err = e
            err_str = str(e)
            print(f"   [analyst] Model '{model_name}' error -> cascading immediately: {err_str[:120]}")
            time.sleep(1.5)
    if last_err:
        print(f"   [analyst] All Gemini models failed for batch: {last_err}")
    return [], None


def _normalize_idea(raw_idea: dict[str, Any], signal_map: dict[str, dict[str, Any]]) -> tuple[dict[str, Any] | None, str, dict[str, Any] | None]:
    title = str(raw_idea.get("title") or "").strip()
    if not title:
        return None, "", None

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
    low_p = platform_raw.lower()
    if "chrome" in low_p or "extension" in low_p:
        platform = "Chrome Extension"
    elif "port" in low_p:
        platform = "iOS -> Android Port"
    elif "android + web" in low_p or "cross" in low_p:
        platform = "Android + Web"
    elif "web" in low_p or "pwa" in low_p or "saas" in low_p:
        platform = "WebApp / PWA"
    else:
        platform = "Android App"

    def _as_str_list(v: Any) -> list[str]:
        if isinstance(v, list):
            return [str(x).strip() for x in v if str(x).strip()][:8]
        if isinstance(v, str) and v.strip():
            return [v.strip()]
        return []

    head_kw = str(raw_idea.get("head_keyword") or raw_idea.get("play_check_keyword") or "").strip()
    idea = {
        "title": title,
        "tagline": str(raw_idea.get("tagline") or "").strip(),
        "platform": platform,
        "opportunity_type": str(raw_idea.get("opportunity_type") or "Tường Play Yếu").strip(),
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
    return idea, head_kw, sig


def _interleave_by_bot(signals: list[dict[str, Any]], max_total: int) -> list[dict[str, Any]]:
    buckets: dict[str, list[dict[str, Any]]] = {}
    for s in signals:
        buckets.setdefault(s["source_bot"], []).append(s)

    bot_order = [
        "store_clone_bot",
        "web_ext_bot",
        "demand_radar_bot",
        "launch_wrapper_bot",
        "pain_hunter_bot",
    ]
    for b in buckets:
        if b not in bot_order:
            bot_order.append(b)

    result: list[dict[str, Any]] = []
    weights = {
        "store_clone_bot": 2,
        "web_ext_bot": 2,
        "demand_radar_bot": 1,
        "launch_wrapper_bot": 1,
        "pain_hunter_bot": 1,
    }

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
    client = genai.Client(api_key=api_key, http_options=types.HttpOptions(timeout=45_000))

    all_ideas: list[dict[str, Any]] = []
    processed_ids: list[str] = []

    print(
        f"-> [Bot 6 v4 Wall-Killer Analyst] Analyzing {len(selected)} signals + Live Top-6 Head-Keyword Wall Audit..."
    )
    sticky_models = list(GEMINI_MODELS)
    for start in range(0, len(selected), batch_size):
        batch = selected[start : start + batch_size]
        raw_ideas, used_model = _call_gemini_batch(
            client, batch, max_ideas_batch=max_ideas_per_batch, preferred_models=sticky_models
        )
        if used_model and sticky_models[0] != used_model:
            sticky_models = [used_model] + [m for m in sticky_models if m != used_model]
        if raw_ideas:
            processed_ids.extend([s["id"] for s in batch])
            for ri in raw_ideas:
                norm, head_kw, sig = _normalize_idea(ri, signal_map)
                if norm:
                    verify_idea_wall_v4(norm, head_kw, sig)
                    all_ideas.append(norm)
        time.sleep(1.2)

    all_ideas.sort(key=lambda x: x["score_total"], reverse=True)
    killed = sum(1 for i in all_ideas if "tường đặc" in i.get("competition_level", "").lower())
    print(f"   [analyst] Verified {len(all_ideas)} ideas (caught & downgraded {killed} locked-wall ideas!).")
    return all_ideas, processed_ids
