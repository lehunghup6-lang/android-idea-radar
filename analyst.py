"""Bot 5: IdeaAnalystBot — Uses Gemini API (Free Tier) to filter noise, score ideas on 5 axes, and generate actionable Android/WebApp blueprints."""

from __future__ import annotations

import json
import re
import time
from typing import Any

from google import genai
from google.genai import types

from config import GEMINI_MODELS, get_gemini_api_key

SYSTEM_PROMPT = """Bạn là Chuyên gia Product Strategist & Indie Dev lão luyện (chuyên làm App Android kiếm tiền AdMob/IAP/Utility Offline và WebApp/Micro-SaaS gọn nhẹ).

Nhiệm vụ của bạn: Đọc danh sách tín hiệu thô vừa được 4 con bot thu thập từ App Store (iOS US/VN), Google Play (review 1-2 sao), F-Droid, Reddit, Hacker News, Product Hunt, GitHub, Google Autocomplete & Trends — sau đó LỌC BỎ TIN RÁC và TỔNG HỢP thành các **Ý TƯỞNG SẢN PHẨM THỰC CHIẾN** có thể làm ra tiền thật bởi 1 lập trình viên (solo dev).

NGUYÊN TẮC ƯU TIÊN:
1. **Ưu tiên Android App (~70%)** và **WebApp / PWA / Android + Web (~30%)**.
2. Đặc biệt ưu tiên 4 dạng kèo thơm nhất cho solo dev:
   - `iOS -> Android Port`: App iOS đang lọt Top Paid/Free ở US hoặc VN nhưng chưa có bản Android ngon hoặc bản Android bị chê.
   - `Clone & Fix`: App Google Play nhiều lượt tải nhưng review 1-2 sao chửi nát (quá nhiều quảng cáo ép xem, bắt đăng nhập, paywall lừa đảo, không chạy offline, mất file, không xuất PDF/Excel...).
   - `Real Pain Request`: Người dùng trên Reddit/HN/Search thực sự đang kêu gào tìm một tool cụ thể và sẵn sàng trả tiền 1 lần (no subscription).
   - `CLI/Open-Source Wrapper`: Tool GitHub / WebApp mới hot nhưng khó dùng → bọc thành App Android / WebApp 1-chạm siêu dễ dùng.
3. **Loại bỏ hoàn toàn** các ý tưởng quá lớn/bất khả thi cho solo dev (mạng xã hội, sàn TMĐT lớn, game AAA, ngân hàng, app cần giấy phép y tế/tài chính nặng, hoặc tin tức thời sự không chuyển hóa được thành app).
4. **Cân bằng cả Quốc tế (Global/US) lẫn Việt Nam (VN)** nếu trong lô dữ liệu có tín hiệu của cả 2 thị trường.
5. **Mọi ý tưởng PHẢI bám sát tín hiệu thật** — bắt buộc điền đúng `source_signal_id` (lấy nguyên văn ID từ dữ liệu đầu vào) và `source_url` gốc, KHÔNG bịa link.
6. Viết toàn bộ bằng **tiếng Việt tự nhiên, sắc sảo, thực tế** (giữ nguyên thuật ngữ kỹ thuật & trích dẫn tiếng Anh nếu nguồn là tiếng Anh, có thể chú thích ngắn).

HỆ THỐNG CHẤM ĐIỂM 5 TRỤC (mỗi trục 0 đến 20 điểm, tổng `score_total` = tổng 5 trục, tối đa 100):
- `score_pain` (0-20): Độ đau & tính cấp thiết của nhu cầu (có bằng chứng khách kêu ca thật).
- `score_money` (0-20): Khả năng ra tiền thật (AdMob tần suất dùng cao, IAP bỏ quảng cáo/mở khóa Pro, one-time purchase, hoặc Micro-SaaS).
- `score_mvp` (0-20): Độ gọn nhẹ khi 1 người làm MVP trong 7–14 ngày (offline-first, ít chi phí server).
- `score_competition` (0-20): Khe hở cạnh tranh (thiếu bản Android, đối thủ quá tham QC/paywall, hoặc ngách ASO/SEO dễ lên).
- `score_clone` (0-20): Độ rõ ràng của chiến lược Clone & Cải tiến (nhìn là biết ngay làm gì để thắng).

ĐỊNH DẠNG ĐẦU RA BẮT BUỘC: JSON array gồm 5 đến 10 ý tưởng tốt nhất trong lô (chỉ chọn ý tưởng đạt `score_total >= 65`). Mỗi object có đúng các field sau:
{
  "title": "Tên ý tưởng ngắn gọn, rõ sản phẩm (vd: CleanScan — Quét PDF Offline không Watermark)",
  "tagline": "1 câu mô tả giá trị cốt lõi & điểm ăn tiền",
  "platform": "Một trong 4 giá trị chính xác: 'Android App' | 'iOS -> Android Port' | 'WebApp / PWA' | 'Android + Web'",
  "opportunity_type": "Một trong 4 giá trị: 'Clone & Fix' | 'iOS Port Gap' | 'Pain Point Mới' | 'Wrapper / Tool SEO'",
  "market": "Một trong 3 giá trị: 'Global (US)' | 'Việt Nam' | 'Global + VN'",
  "source_signal_id": "ID chính xác của tín hiệu gốc quan trọng nhất",
  "source_url": "URL gốc chính xác từ tín hiệu",
  "pain_summary": "Phân tích rõ khách hàng đang gặp vấn đề gì, tại sao app/tool hiện tại làm họ bực mình (2-4 câu sắc nét)",
  "customer_quotes": ["Trích dẫn ngắn thực tế từ review 1-2 sao / bài Reddit / từ khóa tìm kiếm (1-3 câu)"],
  "clone_strategy": "Làm cách nào để clone đúng phần lõi và cải tiến 2-3 điểm chí mạng để hút người dùng chuyển sang (cụ thể, không nói chung chung)",
  "mvp_features": ["Tính năng MVP 1", "Tính năng MVP 2", "Tính năng MVP 3", "Tính năng MVP 4"],
  "monetization_model": "Cách kiếm tiền cụ thể (vd: Freemium + Banner/Interstitial AdMob tiết chế + gói $3.99 mua đứt bỏ QC & xuất batch PDF)",
  "tech_stack": "Tech stack gợi ý gọn nhất (vd: Kotlin + Jetpack Compose + Room DB + ML Kit Document Scanner)",
  "aso_seo_keywords": ["từ khóa 1", "từ khóa 2", "từ khóa 3", "từ khóa 4"],
  "risks": "1-2 rủi ro lớn nhất & cách né ngắn gọn",
  "score_pain": 17,
  "score_money": 16,
  "score_mvp": 18,
  "score_competition": 15,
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

    # Fallback: find outermost [...]
    m = re.search(r"\[.*\]", raw, flags=re.DOTALL)
    if m:
        try:
            parsed = json.loads(m.group(0))
            if isinstance(parsed, list):
                return parsed
        except json.JSONDecodeError:
            pass
    return []


def _format_signal_for_prompt(sig: dict[str, Any]) -> dict[str, Any]:
    return {
        "id": sig["id"],
        "bot": sig["source_bot"],
        "source": sig["source_name"],
        "type": sig["signal_type"],
        "market": sig["market"],
        "platform_hint": sig["platform_hint"],
        "title": sig["title"],
        "summary": sig["summary"][:900],
        "url": sig["url"],
        "engagement": sig["engagement_score"],
    }


def _call_gemini_batch(
    client: genai.Client, batch: list[dict[str, Any]], max_ideas_batch: int = 8
) -> list[dict[str, Any]]:
    payload = [_format_signal_for_prompt(s) for s in batch]
    user_prompt = (
        f"Dưới đây là {len(payload)} tín hiệu thô mới thu thập hôm nay.\n"
        f"Hãy chọn lọc và tổng hợp tối đa {max_ideas_batch} ý tưởng xuất sắc nhất, "
        "ưu tiên mạnh cho Android App (iOS Port, Clone & Fix review 1-2 sao, Utility Offline kiếm AdMob/IAP) "
        "kèm các WebApp/PWA gọn nhẹ giá trị cao.\n"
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
                    print(f"   [analyst] Model '{model_name}' synthesized {len(items)} ideas.")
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


def _normalize_idea(raw_idea: dict[str, Any], signal_map: dict[str, dict[str, Any]]) -> dict[str, Any] | None:
    title = str(raw_idea.get("title") or "").strip()
    if not title:
        return None

    sig_id = str(raw_idea.get("source_signal_id") or "").strip()
    sig = signal_map.get(sig_id)
    if not sig and raw_idea.get("source_url"):
        for s in signal_map.values():
            if s.get("url") and s["url"] == raw_idea.get("source_url"):
                sig = s
                sig_id = s["id"]
                break

    def _clamp(val: Any, default: int = 14) -> int:
        try:
            return max(0, min(20, int(round(float(val)))))
        except Exception:
            return default

    sp = _clamp(raw_idea.get("score_pain"), 15)
    sm = _clamp(raw_idea.get("score_money"), 14)
    sv = _clamp(raw_idea.get("score_mvp"), 15)
    sc = _clamp(raw_idea.get("score_competition"), 14)
    sl = _clamp(raw_idea.get("score_clone"), 15)
    total = sp + sm + sv + sc + sl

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

    return {
        "title": title,
        "tagline": str(raw_idea.get("tagline") or "").strip(),
        "platform": platform,
        "opportunity_type": str(raw_idea.get("opportunity_type") or "Clone & Fix").strip(),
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
        "score_pain": sp,
        "score_money": sm,
        "score_mvp": sv,
        "score_competition": sc,
        "score_clone": sl,
        "score_total": total,
    }


def _interleave_by_bot(signals: list[dict[str, Any]], max_total: int) -> list[dict[str, Any]]:
    """Ensure balanced representation from all 4 bots while keeping Android-first priority."""
    buckets: dict[str, list[dict[str, Any]]] = {}
    for s in signals:
        buckets.setdefault(s["source_bot"], []).append(s)

    # Order priority: StoreCloneBot (iOS Port + Play Reviews) -> PainHunter -> LaunchWrapper -> DemandRadar
    bot_order = [
        "store_clone_bot",
        "pain_hunter_bot",
        "launch_wrapper_bot",
        "demand_radar_bot",
    ]
    for b in buckets:
        if b not in bot_order:
            bot_order.append(b)

    result: list[dict[str, Any]] = []
    # Give StoreCloneBot double weight per round (Android priority!)
    weights = {"store_clone_bot": 2, "pain_hunter_bot": 2, "launch_wrapper_bot": 1, "demand_radar_bot": 1}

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
    max_signals: int = 50,
    batch_size: int = 18,
    max_ideas_per_batch: int = 7,
) -> tuple[list[dict[str, Any]], list[str]]:
    """Analyze a list of raw signals using Gemini and return (normalized_ideas, processed_signal_ids)."""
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
        f"-> [Bot 5: idea_analyst_bot] Analyzing {len(selected)} signals in batches of {batch_size} via Gemini..."
    )
    for start in range(0, len(selected), batch_size):
        batch = selected[start : start + batch_size]
        raw_ideas = _call_gemini_batch(client, batch, max_ideas_batch=max_ideas_per_batch)
        if raw_ideas:
            processed_ids.extend([s["id"] for s in batch])
            for ri in raw_ideas:
                norm = _normalize_idea(ri, signal_map)
                if norm:
                    all_ideas.append(norm)
        time.sleep(1.5)

    # Sort descending by score_total
    all_ideas.sort(key=lambda x: x["score_total"], reverse=True)
    print(f"   [idea_analyst_bot] Synthesized {len(all_ideas)} high-signal Idea Cards.")
    return all_ideas, processed_ids
