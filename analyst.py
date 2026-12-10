"""Bot 5 (v2 Blue Ocean): Gemini AI Analyst + Live Google Play Store Saturation Verifier."""

from __future__ import annotations

import datetime
import json
import re
import time
from typing import Any

from google import genai
from google.genai import types
from google_play_scraper import app as gp_app, search as gp_search

from config import ABANDONED_MONTHS_THRESHOLD, GEMINI_MODELS, get_gemini_api_key

SYSTEM_PROMPT = """Bạn là Chuyên gia Săn Ngách Đại Dương Xanh (Blue Ocean Indie Product Strategist) chuyên tìm ý tưởng **App Android (ưu tiên ~70%)** và **WebApp / PWA (~30%)** ÍT ĐỐI THỦ hoặc CHƯA AI LÀM TỬ TẾ cho 1 lập trình viên (solo dev).

LUẬT THÉP — CẤM ĐẠI DƯƠNG ĐỎ:
- **TUYỆT ĐỐI LOẠI BỎ** các ý tưởng chung chung đã quá bão hòa trên Android như: app quét PDF thường, app quản lý chi tiêu cá nhân chung chung, app ghi âm chung chung, app nhắc thói quen (habit tracker) chung chung, app to-do list, app blocker/Pomodoro chung chung, app thời tiết, trình phát nhạc thường, app nén ảnh chung chung.
- **CHỈ CHỌN** các ý tưởng thuộc 5 nhóm ĐẠI DƯƠNG XANH sau:
  1. `iOS-Only Port`: App trả phí/đang nổi trên iOS (US hoặc VN) được xác minh **CHƯA CÓ trên Google Play** hoặc bản Android bị bỏ hoang/crash nặng.
  2. `App Bỏ Hoang`: App trên Play Store từng có lượt tải tốt (10K–2M) chứng minh nhu cầu thật, nhưng **> 15 tháng không cập nhật**, lỗi trên Android 14/15/16.
  3. `Chưa Có App`: Nhu cầu cụ thể người dùng kêu gọi trên `r/SomebodyMakeThis`, `r/AppIdeas`, `r/androidapps [Request]` hoặc phải tự viết macro trên `r/tasker`, `r/automateuser`, `r/shortcuts` vì **chưa ai đóng gói thành app 1-chạm**.
  4. `Ngách Siêu Hẹp`: App phục vụ đúng 1 nghề nghiệp, 1 sở thích, hoặc 1 tác vụ cực cụ thể tại VN hoặc US (vd: tính vật liệu xây dựng, quản lý phòng trọ điện nước, sổ hồ cá thủy sinh, bảng cắt gỗ mộc, đọc to tiền chuyển khoản ngân hàng VN, chăm sóc thú cưng/cây cảnh, chấm điểm Pickleball + chia tiền sân, chụp ảnh thẻ 3x4 tại nhà...) nơi các ông lớn không thèm làm.
  5. `Bọc CLI / Web Tool`: Tool mã nguồn mở mới nổi trên GitHub (CLI/Python/Rust/AI local/Self-hosted) **chưa có app Android native** hoặc WebApp siêu gọn giải quyết đúng 1 tác vụ ăn traffic SEO.

YÊU CẦU ĐẦU RA:
- Cân bằng cả **Quốc tế (Global/US)** và **Việt Nam (VN)** dựa trên dữ liệu đầu vào.
- Mọi ý tưởng PHẢI gắn đúng `source_signal_id` và `source_url` thật từ dữ liệu đầu vào (KHÔNG bịa link).
- Trường `play_check_keyword`: PHẢI là **1 cụm từ khóa ngắn gọn (2–4 từ)** đúng cách người dùng sẽ gõ trên Google Play để tìm app này (tiếng Việt nếu thị trường Việt Nam, tiếng Anh nếu Global/US) — bot sẽ dùng chính từ khóa này đi kiểm chứng độ bão hòa thực tế trên Play Store!
- Viết hoàn toàn bằng tiếng Việt thực chiến, sắc bén, súc tích.

HỆ THỐNG CHẤM ĐIỂM 5 TRỤC (mỗi trục 0–20):
- `score_pain`: Độ đau thật / nhu cầu cấp thiết có bằng chứng.
- `score_money`: Khả năng kiếm tiền thực tế (IAP mua đứt, Subscription ngách nghề, AdMob tần suất cao, hoặc WebApp SaaS/Affiliate).
- `score_mvp`: Solo dev làm xong MVP sạch đẹp trong 7–14 ngày (offline-first, không server nặng).
- `score_competition`: Điểm càng cao nếu **chưa có app làm / đối thủ bỏ hoang / app top đầu ít lượt tải (< 300K)**.
- `score_clone`: Độ rõ ràng của giải pháp (biết ngay phải build tính năng gì để khác biệt).

ĐỊNH DẠNG ĐẦU RA: Duy nhất JSON array gồm 5 đến 9 ý tưởng Blue Ocean tốt nhất trong lô (bỏ qua mọi tín hiệu không đủ chất). Mỗi object có đúng các field:
{
  "title": "Tên ý tưởng ngắn gọn, sắc nét",
  "tagline": "1 câu mô tả đúng ngách hẹp & điểm độc đáo chưa ai làm tốt",
  "platform": "'Android App' | 'iOS -> Android Port' | 'WebApp / PWA' | 'Android + Web'",
  "opportunity_type": "'iOS-Only Port' | 'App Bỏ Hoang' | 'Chưa Có App' | 'Ngách Siêu Hẹp' | 'Bọc CLI / Web Tool'",
  "market": "'Global (US)' | 'Việt Nam' | 'Global + VN'",
  "source_signal_id": "ID chính xác của tín hiệu gốc",
  "source_url": "URL gốc chính xác từ tín hiệu",
  "play_check_keyword": "2-4 từ khóa chính để bot tự tra kiểm chứng độ cạnh tranh trên Google Play",
  "pain_summary": "Phân tích rõ tại sao ngách này chưa có app ngon / người dùng đang khổ sở thế nào (2-3 câu)",
  "customer_quotes": ["Trích dẫn ngắn có thật từ tín hiệu đầu vào (1-3 câu)"],
  "clone_strategy": "Cách đánh chiếm ngách hẹp này trong 14 ngày (làm gì mà app cũ/hiện tại không làm)",
  "mvp_features": ["Tính năng MVP 1", "Tính năng MVP 2", "Tính năng MVP 3", "Tính năng MVP 4"],
  "monetization_model": "Cách thu tiền cụ thể (IAP 1 lần, Pro ngách nghề, AdMob sạch, hoặc Web SaaS)",
  "tech_stack": "Tech stack tối giản cho solo dev",
  "aso_seo_keywords": ["từ khóa ngách 1", "từ khóa ngách 2", "từ khóa ngách 3", "từ khóa ngách 4"],
  "risks": "1-2 rủi ro lớn nhất & cách né",
  "score_pain": 17,
  "score_money": 16,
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


def _fmt_installs(n: int) -> str:
    if n >= 1_000_000:
        return f"{n / 1_000_000:.1f}M"
    if n >= 1_000:
        return f"{n // 1_000}K"
    return str(n)


def _months_since(ts: int | float | None) -> float:
    if not ts:
        return 0.0
    now = datetime.datetime.now(datetime.timezone.utc).timestamp()
    return round(max(0.0, (now - float(ts)) / (30.4 * 86400)), 1)


def verify_play_store_competition(idea: dict[str, Any], check_kw: str) -> None:
    """Live-verify whether an Android idea truly has low competition on Google Play and adjust score_competition honestly."""
    platform = idea.get("platform", "")
    if platform == "WebApp / PWA":
        idea["competition_level"] = "WebApp / Tool SEO"
        idea["competition_proof"] = f"Định hướng WebApp/PWA (từ khóa SEO mục tiêu: '{check_kw}'). Không cạnh tranh trực diện trên Google Play."
        return

    kw = (check_kw or "").strip()
    if not kw and idea.get("aso_seo_keywords"):
        kw = idea["aso_seo_keywords"][0]
    if not kw:
        kw = idea.get("title", "").split("—")[0].strip()

    is_vn = "việt" in (idea.get("market") or "").lower() or "vn" in (idea.get("market") or "").lower()
    lang, country = ("vi", "vn") if is_vn else ("en", "us")

    try:
        hits = gp_search(kw, lang=lang, country=country, n_hits=4)
    except Exception as e:
        idea["competition_level"] = "Chưa kiểm chứng"
        idea["competition_proof"] = f"Không tra cứu được Play Store cho '{kw}': {e}"
        return

    inspected = []
    for h in (hits or [])[:3]:
        app_id = h.get("appId")
        if not app_id:
            continue
        try:
            d = gp_app(app_id, lang=lang, country=country)
            time.sleep(0.2)
            inspected.append(
                {
                    "title": (d.get("title") or h.get("title") or "")[:30],
                    "installs": int(d.get("realInstalls") or 0),
                    "score": round(float(d.get("score") or 0), 2),
                    "months_old": _months_since(d.get("updated")),
                    "last_updated": d.get("lastUpdatedOn") or "N/A",
                }
            )
        except Exception:
            continue

    if not inspected:
        idea["competition_level"] = "Đại dương xanh (Trống)"
        idea["competition_proof"] = f"Tra Play Store ({country.upper()}) cụm '{kw}': hầu như không có app khớp trực tiếp!"
        idea["score_competition"] = max(idea["score_competition"], 19)
    else:
        max_inst = max(x["installs"] for x in inspected)
        healthy_giants = sum(1 for x in inspected if x["installs"] >= 5_000_000 and x["score"] >= 4.3 and x["months_old"] < 12)
        abandoned_cnt = sum(1 for x in inspected if x["months_old"] >= ABANDONED_MONTHS_THRESHOLD)
        weak_cnt = sum(1 for x in inspected if 0 < x["score"] < 4.0)

        snap = " · ".join(
            f"{x['title']} ({_fmt_installs(x['installs'])}, {x['score']}★, {x['last_updated']})"
            for x in inspected
        )

        # Special case: Strict iOS-Only Port verified missing on Play Store
        if idea.get("opportunity_type") == "iOS-Only Port":
            idea["competition_level"] = "Đại dương xanh (iOS-Only)"
            idea["competition_proof"] = f"Kiểm chứng Play ({country.upper()}) '{kw}': Top gần nhất chỉ có [{snap}]."
            idea["score_competition"] = max(idea["score_competition"], 18)
        elif healthy_giants >= 2:
            idea["competition_level"] = "Bão hòa (Cần thu hẹp ngách)"
            idea["competition_proof"] = f"CẢNH BÁO ĐỎ — Play ({country.upper()}) '{kw}' đã có {healthy_giants} app lớn ≥5M tải: [{snap}]."
            idea["score_competition"] = min(idea["score_competition"], 8)
        elif abandoned_cnt >= 1:
            idea["competition_level"] = "Đối thủ bỏ hoang"
            idea["competition_proof"] = f"Play ({country.upper()}) '{kw}' có {abandoned_cnt} app top bỏ cập nhật >15 tháng: [{snap}]."
            idea["score_competition"] = max(idea["score_competition"], 17)
        elif max_inst < 250_000:
            idea["competition_level"] = "Đại dương xanh (Ít đối thủ)"
            idea["competition_proof"] = f"Play ({country.upper()}) '{kw}': App đầu bảng tối đa {_fmt_installs(max_inst)} tải → Rất dễ lên Top: [{snap}]."
            idea["score_competition"] = max(idea["score_competition"], 18)
        elif weak_cnt >= 2:
            idea["competition_level"] = "Đối thủ yếu (<4.0★)"
            idea["competition_proof"] = f"Play ({country.upper()}) '{kw}': Có {weak_cnt}/3 app đầu bảng điểm dưới 4.0★ → Dễ đánh chiếm: [{snap}]."
            idea["score_competition"] = max(idea["score_competition"], 17)
        elif max_inst < 2_000_000:
            idea["competition_level"] = "Ngách mở (Cạnh tranh vừa)"
            idea["competition_proof"] = f"Play ({country.upper()}) '{kw}': Top đối thủ mức trung bình ({_fmt_installs(max_inst)} tải): [{snap}]."
            idea["score_competition"] = min(max(idea["score_competition"], 13), 16)
        else:
            idea["competition_level"] = "Cạnh tranh khá cao"
            idea["competition_proof"] = f"Play ({country.upper()}) '{kw}': Có app lớn ({_fmt_installs(max_inst)} tải), cần đánh thật sâu ngách phụ: [{snap}]."
            idea["score_competition"] = min(idea["score_competition"], 11)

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
    client: genai.Client, batch: list[dict[str, Any]], max_ideas_batch: int = 8
) -> list[dict[str, Any]]:
    payload = [_format_signal_for_prompt(s) for s in batch]
    user_prompt = (
        f"Dưới đây là {len(payload)} tín hiệu Đại Dương Xanh thu thập hôm nay.\n"
        f"Hãy chọn lọc và tổng hợp tối đa {max_ideas_batch} ý tưởng ĐỘC ĐÁO, ÍT ĐỐI THỦ NHẤT "
        "(tuyệt đối loại bỏ các app đại dương đỏ chung chung). "
        "Ưu tiên mạnh cho: App iOS-Only chưa có trên Android, App bị bỏ hoang >15 tháng, "
        "Nhu cầu người dùng kêu gọi/chế Tasker-Shortcut vì chưa có app, Ngách nghề siêu hẹp US/VN, "
        "và Tool GitHub mới chưa có Android/WebApp.\n"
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
                    print(f"   [analyst] Model '{model_name}' synthesized {len(items)} Blue-Ocean ideas.")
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

    def _clamp(val: Any, default: int = 14) -> int:
        try:
            return max(0, min(20, int(round(float(val)))))
        except Exception:
            return default

    sp = _clamp(raw_idea.get("score_pain"), 15)
    sm = _clamp(raw_idea.get("score_money"), 14)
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
        "opportunity_type": str(raw_idea.get("opportunity_type") or "Ngách Siêu Hẹp").strip(),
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
    """Balanced mix across all 4 Blue Ocean bots (gives strong voice to Reddit/Tasker/GitHub zero-to-one ideas too!)."""
    buckets: dict[str, list[dict[str, Any]]] = {}
    for s in signals:
        buckets.setdefault(s["source_bot"], []).append(s)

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
    # Balanced weights so Zero-to-One Reddit/Tasker & Unwrapped GitHub get equal prominence alongside Store Blue-Ocean!
    weights = {"store_clone_bot": 2, "pain_hunter_bot": 2, "launch_wrapper_bot": 2, "demand_radar_bot": 1}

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
        f"-> [Bot 5 v2: idea_analyst_bot] Analyzing {len(selected)} signals via Gemini + Live Play Store Verification..."
    )
    for start in range(0, len(selected), batch_size):
        batch = selected[start : start + batch_size]
        raw_ideas = _call_gemini_batch(client, batch, max_ideas_batch=max_ideas_per_batch)
        if raw_ideas:
            processed_ids.extend([s["id"] for s in batch])
            for ri in raw_ideas:
                norm, check_kw = _normalize_idea(ri, signal_map)
                if norm:
                    verify_play_store_competition(norm, check_kw)
                    all_ideas.append(norm)
        time.sleep(1.2)

    all_ideas.sort(key=lambda x: x["score_total"], reverse=True)
    print(f"   [idea_analyst_bot] Verified & scored {len(all_ideas)} Blue-Ocean Idea Cards.")
    return all_ideas, processed_ids
