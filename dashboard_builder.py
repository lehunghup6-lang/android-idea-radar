"""Builds daily Markdown reports and the static Light Mode IdeaRadar v4 Dashboard (Top-6 Wall-Killer + Chrome Ext & WebApp SEO)."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from config import DOCS_DIR, REPORTS_DIR


def _is_pass_wall_v4(idea: dict[str, Any]) -> bool:
    lvl = (idea.get("competition_level") or "").lower()
    if "tường đặc" in lvl or "ít người tìm" in lvl or "sa mạc" in lvl:
        return False
    return True


def build_markdown_report(
    ideas: list[dict[str, Any]],
    signals_count: int,
    new_signals_count: int,
    run_date_str: str | None = None,
) -> tuple[Path, Path]:
    now_utc = datetime.now(timezone.utc)
    date_slug = run_date_str or now_utc.strftime("%Y-%m-%d")
    report_path = REPORTS_DIR / f"{date_slug}.md"
    latest_path = REPORTS_DIR / "LATEST.md"

    passed = [i for i in ideas if _is_pass_wall_v4(i)]
    blocked = [i for i in ideas if not _is_pass_wall_v4(i)]
    ext_cnt = sum(1 for i in passed if i.get("platform") == "Chrome Extension")
    web_cnt = sum(1 for i in passed if "web" in (i.get("platform") or "").lower())
    android_cnt = sum(1 for i in passed if "android" in (i.get("platform") or "").lower() or "port" in (i.get("platform") or "").lower())

    lines: list[str] = [
        f"# Báo Cáo IdeaRadar v4 — Soi Tường Top 6 + Chrome Ext & WebApp SEO ({date_slug})",
        "",
        f"- **Thời gian cập nhật (UTC):** `{now_utc.strftime('%Y-%m-%d %H:%M UTC')}`",
        f"- **Tín hiệu quét phiên này:** `{signals_count}` (mới: `{new_signals_count}`)",
        f"- **Đạt chuẩn (qua bài test Tường Top 6):** `{len(passed)}` *(Android Tường Yếu: `{android_cnt}` · Chrome Ext: `{ext_cnt}` · WebApp/Hybrid: `{web_cnt}`)* | **Bị chặn Tường đặc/Ít cầu:** `{len(blocked)}`",
        "",
        "---",
        "",
        "## Bảng Xếp Hạng Ý Tưởng Đạt Chuẩn (Đã Loại Bỏ Tường Đặc ≥3/6 App ≥4.5★)",
        "",
        "| # | Điểm | Kiểm chứng Tường Top 6 / Kênh | Nền tảng | Thị trường | Ý tưởng | Nguồn |",
        "|---:|---:|---|---|---|---|---|",
    ]

    for idx, idea in enumerate(passed[:24], start=1):
        title_clean = idea["title"].replace("|", "-")
        comp = (idea.get("competition_level") or "N/A").replace("|", "-")
        src_link = f"[{idea['source_name']}]({idea['source_url']})" if idea.get("source_url") else idea["source_name"]
        lines.append(
            f"| {idx} | **{idea['score_total']}** | {comp} | {idea['platform']} | {idea['market']} | {title_clean} | {src_link} |"
        )

    if blocked:
        lines.extend(["", "### Các kèo bị Wall-Killer v4 tự động đánh rớt (để bạn tham khảo khỏi mất công làm)", ""])
        for idea in blocked[:10]:
            lines.append(f"- ~~{idea['title']}~~ (`{idea['score_total']}/100` — **{idea['competition_level']}**): {idea.get('competition_proof', '')}")

    lines.extend(["", "---", "", "## Chi Tiết Blueprint Top 15 Ý Tưởng Đạt Chuẩn", ""])

    for idx, idea in enumerate(passed[:15], start=1):
        lines.append(f"### {idx}. {idea['title']} — `{idea['score_total']}/100`")
        if idea.get("tagline"):
            lines.append(f"> {idea['tagline']}")
        lines.append("")
        lines.append(
            f"- **Nền tảng:** `{idea['platform']}` | **Cơ hội:** `{idea['opportunity_type']}` | "
            f"**Thị trường:** `{idea['market']}` | **Xác minh:** `{idea.get('competition_level', 'N/A')}`"
        )
        if idea.get("competition_proof"):
            lines.append(f"- **Bằng chứng Top 6 thực tế:** {idea['competition_proof']}")
        lines.append(
            f"- **Điểm 5 trục (/20):** Pain `{idea['score_pain']}` · Tiền `{idea['score_money']}` · "
            f"MVP `{idea['score_mvp']}` · Cửa vào `{idea['score_competition']}` · Giải pháp `{idea['score_clone']}`"
        )
        if idea.get("source_url"):
            lines.append(f"- **Nguồn gốc:** [{idea['source_name']}]({idea['source_url']})")
        if idea.get("pain_summary"):
            lines.append(f"- **Nỗi đau & Cơ hội:** {idea['pain_summary']}")
        if idea.get("customer_quotes"):
            quotes = "; ".join(f'"{q}"' for q in idea["customer_quotes"][:3])
            lines.append(f"- **Trích dẫn thực tế:** {quotes}")
        if idea.get("clone_strategy"):
            lines.append(f"- **Chiến lược thắng & kéo user:** {idea['clone_strategy']}")
        if idea.get("mvp_features"):
            lines.append("- **Tính năng MVP (5–14 ngày):** " + " · ".join(idea["mvp_features"]))
        if idea.get("monetization_model"):
            lines.append(f"- **Mô hình kiếm tiền:** {idea['monetization_model']}")
        if idea.get("tech_stack"):
            lines.append(f"- **Tech Stack:** `{idea['tech_stack']}`")
        if idea.get("aso_seo_keywords"):
            lines.append("- **Từ khóa ASO / SEO:** " + ", ".join(f"`{k}`" for k in idea["aso_seo_keywords"]))
        if idea.get("risks"):
            lines.append(f"- **Rủi ro & Cách né:** {idea['risks']}")
        lines.append("")

    content = "\n".join(lines).strip() + "\n"
    report_path.write_text(content, encoding="utf-8")
    latest_path.write_text(content, encoding="utf-8")
    return report_path, latest_path


def build_dashboard(
    ideas: list[dict[str, Any]],
    recent_signals: list[dict[str, Any]],
    run_history: list[dict[str, Any]],
) -> Path:
    now_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    passed = [i for i in ideas if _is_pass_wall_v4(i)]
    payload = {
        "generated_at": now_utc,
        "version": "v4-wall-killer",
        "stats": {
            "total_ideas": len(ideas),
            "passed_ideas": len(passed),
            "blocked_walls": len(ideas) - len(passed),
            "android_open": sum(
                1 for i in passed if "android" in i.get("platform", "").lower() or "port" in i.get("platform", "").lower()
            ),
            "chrome_ext": sum(1 for i in passed if i.get("platform") == "Chrome Extension"),
            "web_ideas": sum(1 for i in passed if "web" in i.get("platform", "").lower()),
            "top_score": max((int(i.get("score_total", 0)) for i in passed), default=0),
            "total_signals": len(recent_signals),
        },
        "ideas": ideas,
        "signals": recent_signals,
        "runs": run_history,
    }

    json_str = json.dumps(payload, ensure_ascii=False, indent=2)
    (DOCS_DIR / "data.json").write_text(json_str, encoding="utf-8")
    safe_js = json_str.replace("</", "<\\/")
    (DOCS_DIR / "data.js").write_text(f"window.__IDEA_RADAR_DATA__ = {safe_js};\n", encoding="utf-8")

    html_path = DOCS_DIR / "index.html"
    html_path.write_text(DASHBOARD_HTML, encoding="utf-8")
    (DOCS_DIR / ".nojekyll").write_text("", encoding="utf-8")
    return html_path


DASHBOARD_HTML = r"""<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>IdeaRadar v4 — Soi Tường Top 6 + Chrome Ext &amp; WebApp SEO</title>
  <style>
    :root {
      --bg: #F4F6F9;
      --surface: #FFFFFF;
      --surface-subtle: #F8FAFC;
      --surface-hover: #F1F5F9;
      --border: #E2E8F0;
      --border-strong: #CBD5E1;
      --ink: #0F172A;
      --ink-2: #334155;
      --muted: #64748B;
      --primary: #2563EB;
      --primary-hover: #1D4ED8;
      --primary-soft: #EFF6FF;
      --primary-border: #BFDBFE;
      --emerald: #059669;
      --emerald-soft: #ECFDF5;
      --emerald-ink: #065F46;
      --amber: #D97706;
      --amber-soft: #FFFBEB;
      --amber-ink: #92400E;
      --rose: #E11D48;
      --rose-soft: #FFF1F2;
      --rose-ink: #9F1239;
      --indigo: #4F46E5;
      --indigo-soft: #EEF2FF;
      --indigo-ink: #3730A3;
      --shadow-card: 0 1px 2px rgba(15, 23, 42, 0.04), 0 4px 12px rgba(15, 23, 42, 0.03);
      --shadow-elevated: 0 10px 30px rgba(15, 23, 42, 0.12), 0 2px 8px rgba(15, 23, 42, 0.06);
      --radius-lg: 14px;
      --radius-md: 10px;
      --radius-sm: 8px;
    }

    *, *::before, *::after { box-sizing: border-box; }
    html, body {
      margin: 0; padding: 0; background-color: var(--bg); color: var(--ink);
      font-family: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      font-size: 14px; line-height: 1.48; -webkit-font-smoothing: antialiased; overflow-x: hidden;
    }
    :focus-visible { outline: 2px solid var(--primary); outline-offset: 2px; }
    button, input, select, textarea { font-family: inherit; font-size: inherit; }
    .tabular { font-variant-numeric: tabular-nums; }

    .topbar {
      position: sticky; top: 0; z-index: 30;
      background-color: rgba(255, 255, 255, 0.94);
      backdrop-filter: blur(10px); border-bottom: 1px solid var(--border);
    }
    .topbar-inner {
      max-width: 1360px; margin: 0 auto; padding: 12px 20px;
      display: flex; align-items: center; justify-content: space-between; gap: 16px; flex-wrap: wrap;
    }
    .brand { display: flex; align-items: center; gap: 12px; }
    .brand-icon {
      width: 38px; height: 38px; border-radius: 10px; background-color: var(--primary); color: #FFFFFF;
      display: grid; place-items: center; flex-shrink: 0; box-shadow: 0 2px 6px rgba(37, 99, 235, 0.25);
    }
    .brand-title { margin: 0; font-size: 16px; font-weight: 700; letter-spacing: -0.015em; color: var(--ink); line-height: 1.2; }
    .brand-sub { font-size: 12px; color: var(--muted); margin-top: 2px; display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }
    .live-pill {
      display: inline-flex; align-items: center; gap: 5px; font-size: 11px; font-weight: 600;
      padding: 2px 8px; border-radius: 999px; background-color: var(--emerald-soft); color: var(--emerald-ink); border: 1px solid #A7F3D0;
    }
    .live-dot { width: 6px; height: 6px; border-radius: 50%; background-color: var(--emerald); }

    .topbar-actions { display: flex; align-items: center; gap: 10px; flex-wrap: wrap; }
    .segmented {
      display: inline-flex; background-color: var(--surface-subtle);
      border: 1px solid var(--border); border-radius: var(--radius-md); padding: 3px; gap: 2px;
    }
    .seg-btn {
      display: inline-flex; align-items: center; gap: 6px; border: none; background: transparent;
      color: var(--ink-2); font-weight: 600; font-size: 13px; padding: 7px 12px;
      border-radius: 7px; cursor: pointer; min-height: 36px;
      transition: background-color 150ms ease, color 150ms ease;
    }
    .seg-btn:hover { color: var(--ink); background-color: rgba(15, 23, 42, 0.04); }
    .seg-btn.active { background-color: var(--surface); color: var(--primary); box-shadow: 0 1px 2px rgba(15, 23, 42, 0.08); }
    .seg-count { font-size: 11px; font-weight: 600; padding: 1px 6px; border-radius: 999px; background-color: var(--surface-hover); color: var(--muted); }
    .seg-btn.active .seg-count { background-color: var(--primary-soft); color: var(--primary); }

    .btn {
      display: inline-flex; align-items: center; justify-content: center; gap: 6px;
      border-radius: var(--radius-sm); font-weight: 600; font-size: 13px; padding: 8px 13px;
      min-height: 38px; cursor: pointer; text-decoration: none;
      border: 1px solid var(--border); background-color: var(--surface); color: var(--ink-2);
      transition: background-color 150ms ease, border-color 150ms ease, color 150ms ease;
    }
    .btn:hover { background-color: var(--surface-hover); border-color: var(--border-strong); color: var(--ink); }
    .btn-primary { background-color: var(--primary); border-color: var(--primary); color: #FFFFFF; }
    .btn-primary:hover { background-color: var(--primary-hover); border-color: var(--primary-hover); color: #FFFFFF; }

    .container { max-width: 1360px; margin: 0 auto; padding: 20px; }

    .kpi-grid { display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 12px; margin-bottom: 18px; }
    .kpi-card {
      background-color: var(--surface); border: 1px solid var(--border);
      border-radius: var(--radius-lg); padding: 14px 16px; box-shadow: var(--shadow-card);
      display: flex; align-items: flex-start; justify-content: space-between; gap: 10px;
    }
    .kpi-label { font-size: 12px; font-weight: 500; color: var(--muted); margin-bottom: 4px; }
    .kpi-value { font-size: 24px; font-weight: 700; letter-spacing: -0.02em; color: var(--ink); line-height: 1.15; }
    .kpi-note { font-size: 11px; color: var(--muted); margin-top: 4px; }
    .kpi-icon { width: 34px; height: 34px; border-radius: 9px; display: grid; place-items: center; flex-shrink: 0; }
    .kpi-icon.emerald { background-color: var(--emerald-soft); color: var(--emerald); }
    .kpi-icon.indigo { background-color: var(--indigo-soft); color: var(--indigo); }
    .kpi-icon.blue { background-color: var(--primary-soft); color: var(--primary); }
    .kpi-icon.rose { background-color: var(--rose-soft); color: var(--rose); }
    .kpi-icon.slate { background-color: var(--surface-hover); color: var(--ink-2); }

    .filter-panel {
      background-color: var(--surface); border: 1px solid var(--border);
      border-radius: var(--radius-lg); padding: 14px 16px; box-shadow: var(--shadow-card);
      margin-bottom: 18px; display: flex; flex-direction: column; gap: 12px;
    }
    .filter-row { display: flex; align-items: center; gap: 10px; flex-wrap: wrap; }
    .search-wrap { position: relative; flex: 1 1 260px; min-width: 200px; }
    .search-icon { position: absolute; left: 11px; top: 50%; transform: translateY(-50%); color: var(--muted); pointer-events: none; }
    .search-input {
      width: 100%; min-height: 38px; padding: 8px 12px 8px 34px;
      border-radius: var(--radius-sm); border: 1px solid var(--border);
      background-color: var(--surface-subtle); color: var(--ink);
      transition: border-color 150ms ease, background-color 150ms ease;
    }
    .search-input:focus { background-color: var(--surface); border-color: var(--primary); outline: none; }
    .select-control {
      min-height: 38px; padding: 7px 10px; border-radius: var(--radius-sm);
      border: 1px solid var(--border); background-color: var(--surface-subtle);
      color: var(--ink-2); font-weight: 500; cursor: pointer;
    }

    .pill-row { display: flex; align-items: center; gap: 6px; flex-wrap: wrap; }
    .filter-pill {
      border: 1px solid var(--border); background-color: var(--surface-subtle);
      color: var(--ink-2); border-radius: 999px; padding: 6px 12px; min-height: 34px;
      font-size: 12.5px; font-weight: 600; cursor: pointer;
      transition: background-color 150ms ease, border-color 150ms ease, color 150ms ease;
    }
    .filter-pill:hover { border-color: var(--border-strong); color: var(--ink); }
    .filter-pill.active { background-color: var(--primary-soft); border-color: var(--primary-border); color: var(--primary); }
    .result-meta { margin-left: auto; font-size: 12.5px; color: var(--muted); font-weight: 500; }

    .ideas-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px; }
    .idea-card {
      background-color: var(--surface); border: 1px solid var(--border);
      border-radius: var(--radius-lg); padding: 18px 20px; box-shadow: var(--shadow-card);
      display: flex; flex-direction: column; gap: 11px;
      transition: border-color 150ms ease, transform 150ms ease;
    }
    .idea-card:hover { border-color: var(--primary-border); transform: translateY(-1px); }

    .card-top { display: flex; align-items: flex-start; justify-content: space-between; gap: 10px; }
    .badges { display: flex; align-items: center; gap: 6px; flex-wrap: wrap; }
    .badge {
      display: inline-flex; align-items: center; gap: 4px; font-size: 11.5px; font-weight: 600;
      padding: 3px 8px; border-radius: 6px; border: 1px solid transparent; white-space: nowrap;
    }
    .badge-pass { background-color: var(--emerald-soft); color: var(--emerald-ink); border-color: #A7F3D0; }
    .badge-ext { background-color: var(--indigo-soft); color: var(--indigo-ink); border-color: #C7D2FE; }
    .badge-web { background-color: var(--primary-soft); color: var(--primary); border-color: var(--primary-border); }
    .badge-warn { background-color: var(--amber-soft); color: var(--amber-ink); border-color: #FDE68A; }
    .badge-danger { background-color: var(--rose-soft); color: var(--rose-ink); border-color: #FECDD3; }
    .badge-neutral { background-color: var(--surface-hover); color: var(--ink-2); border-color: var(--border); }

    .score-group { display: flex; align-items: center; gap: 6px; flex-shrink: 0; }
    .score-chip { display: inline-flex; align-items: baseline; gap: 2px; padding: 4px 10px; border-radius: 8px; font-weight: 700; font-size: 15px; }
    .score-high { background-color: var(--emerald-soft); color: var(--emerald-ink); }
    .score-mid { background-color: var(--primary-soft); color: var(--primary); }
    .score-low { background-color: var(--surface-hover); color: var(--ink-2); }
    .score-chip small { font-size: 11px; font-weight: 500; opacity: 0.75; }

    .icon-btn {
      width: 36px; height: 36px; border-radius: 8px; border: 1px solid var(--border);
      background-color: var(--surface); color: var(--muted); display: grid; place-items: center; cursor: pointer;
      transition: background-color 150ms ease, color 150ms ease, border-color 150ms ease;
    }
    .icon-btn:hover { background-color: var(--surface-hover); color: var(--ink); }
    .icon-btn.saved { background-color: var(--amber-soft); border-color: #FDE68A; color: var(--amber); }

    .card-title { margin: 0; font-size: 16px; font-weight: 700; letter-spacing: -0.015em; color: var(--ink); line-height: 1.32; cursor: pointer; }
    .card-title:hover { color: var(--primary); }
    .card-tagline { margin: 3px 0 0 0; font-size: 13px; color: var(--ink-2); }

    .proof-box {
      padding: 8px 11px; border-radius: var(--radius-sm);
      background-color: var(--emerald-soft); border: 1px solid #A7F3D0; color: var(--emerald-ink);
      font-size: 12px; line-height: 1.44; display: flex; align-items: flex-start; gap: 7px;
    }
    .proof-box.ext { background-color: var(--indigo-soft); border-color: #C7D2FE; color: var(--indigo-ink); }
    .proof-box.warn { background-color: var(--amber-soft); border-color: #FDE68A; color: var(--amber-ink); }
    .proof-box.danger { background-color: var(--rose-soft); border-color: #FECDD3; color: var(--rose-ink); }
    .proof-box svg { flex-shrink: 0; margin-top: 2px; }

    .card-pain {
      margin: 0; font-size: 13px; color: var(--muted);
      display: -webkit-box; -webkit-line-clamp: 3; -webkit-box-orient: vertical; overflow: hidden;
    }

    .axes-strip {
      display: grid; grid-template-columns: repeat(5, minmax(0, 1fr));
      gap: 10px; padding: 10px 12px; border-radius: var(--radius-md);
      background-color: var(--surface-subtle); border: 1px solid var(--border);
    }
    .axis-item { display: flex; flex-direction: column; gap: 4px; }
    .axis-head { display: flex; justify-content: space-between; font-size: 11px; color: var(--muted); font-weight: 500; }
    .axis-head strong { color: var(--ink); font-weight: 700; }
    .axis-track { height: 5px; border-radius: 999px; background-color: #E2E8F0; overflow: hidden; }
    .axis-fill { height: 100%; border-radius: 999px; background-color: var(--primary); }
    .axis-fill.high { background-color: var(--emerald); }

    .card-meta-line { display: flex; flex-direction: column; gap: 6px; font-size: 12.5px; color: var(--ink-2); }
    .card-meta-line .meta-row { display: flex; align-items: flex-start; gap: 7px; }
    .card-meta-line svg { flex-shrink: 0; margin-top: 2px; color: var(--muted); }
    .card-meta-line strong { color: var(--ink); font-weight: 600; }

    .card-footer {
      margin-top: auto; padding-top: 10px; border-top: 1px solid var(--border);
      display: flex; align-items: center; justify-content: space-between; gap: 8px; flex-wrap: wrap;
    }
    .status-select {
      min-height: 34px; padding: 4px 8px; border-radius: 7px; border: 1px solid var(--border);
      background-color: var(--surface-subtle); color: var(--ink-2); font-size: 12px; font-weight: 600; cursor: pointer;
    }
    .footer-actions { display: flex; align-items: center; gap: 6px; }

    .signals-list { display: flex; flex-direction: column; gap: 10px; }
    .signal-row {
      background-color: var(--surface); border: 1px solid var(--border);
      border-radius: var(--radius-md); padding: 14px 16px; box-shadow: var(--shadow-card);
      display: flex; flex-direction: column; gap: 6px;
    }
    .signal-head { display: flex; align-items: center; justify-content: space-between; gap: 10px; flex-wrap: wrap; }
    .signal-title { font-weight: 600; color: var(--ink); text-decoration: none; font-size: 14px; }
    .signal-title:hover { color: var(--primary); text-decoration: underline; }
    .signal-summary { margin: 0; font-size: 13px; color: var(--ink-2); word-break: break-word; }

    .drawer-backdrop { position: fixed; inset: 0; background-color: rgba(15, 23, 42, 0.42); z-index: 50; display: none; justify-content: flex-end; }
    .drawer-backdrop.open { display: flex; }
    .drawer { width: min(680px, 100vw); height: 100%; background-color: var(--surface); box-shadow: var(--shadow-elevated); display: flex; flex-direction: column; overflow: hidden; }
    .drawer-header { padding: 16px 20px; border-bottom: 1px solid var(--border); display: flex; align-items: flex-start; justify-content: space-between; gap: 12px; }
    .drawer-body { padding: 20px; overflow-y: auto; display: flex; flex-direction: column; gap: 14px; }
    .detail-section { background-color: var(--surface-subtle); border: 1px solid var(--border); border-radius: var(--radius-md); padding: 14px 16px; }
    .detail-section h4 { margin: 0 0 8px 0; font-size: 12px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.03em; color: var(--muted); }
    .detail-section p { margin: 0; color: var(--ink); font-size: 13.5px; }
    .quote-list { margin: 8px 0 0 0; padding: 0; list-style: none; display: flex; flex-direction: column; gap: 6px; }
    .quote-list li { font-size: 13px; color: var(--ink-2); background-color: var(--surface); border-left: 3px solid var(--amber); padding: 8px 10px; border-radius: 0 6px 6px 0; }
    .mvp-list { margin: 0; padding-left: 18px; display: flex; flex-direction: column; gap: 5px; font-size: 13.5px; }
    .kw-wrap { display: flex; flex-wrap: wrap; gap: 6px; }
    .kw-chip { font-size: 12px; font-weight: 600; padding: 4px 9px; border-radius: 6px; background-color: var(--surface); border: 1px solid var(--border); color: var(--ink-2); }
    .notes-area { width: 100%; min-height: 82px; padding: 10px 12px; border-radius: var(--radius-sm); border: 1px solid var(--border); background-color: var(--surface); color: var(--ink); resize: vertical; }
    .empty-state { background-color: var(--surface); border: 1px dashed var(--border-strong); border-radius: var(--radius-lg); padding: 42px 20px; text-align: center; color: var(--muted); }
    .hidden { display: none !important; }

    @media (max-width: 1080px) { .kpi-grid { grid-template-columns: repeat(3, minmax(0, 1fr)); } .ideas-grid { grid-template-columns: 1fr; } }
    @media (max-width: 720px) {
      .topbar-inner { padding: 10px 14px; } .container { padding: 14px; }
      .kpi-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px; } .kpi-value { font-size: 20px; }
      .axes-strip { grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 8px; padding: 9px 10px; }
      .axis-head { font-size: 10px; gap: 2px; } .seg-btn { padding: 7px 9px; font-size: 12px; }
    }
    @media (prefers-reduced-motion: reduce) { *, *::before, *::after { transition: none !important; } }
  </style>
</head>
<body>
  <header class="topbar">
    <div class="topbar-inner">
      <div class="brand">
        <div class="brand-icon" aria-hidden="true">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round">
            <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10"/><path d="m9 12 2 2 4-4"/>
          </svg>
        </div>
        <div>
          <h1 class="brand-title">IdeaRadar v4 — Soi Tường Top 6 + Chrome Ext &amp; WebApp</h1>
          <div class="brand-sub">
            <span class="live-pill"><span class="live-dot"></span>Wall-Killer: Tự loại ≥3/6 app ≥4.5★</span>
            <span id="updatedAt" class="tabular">Đang tải...</span>
          </div>
        </div>
      </div>

      <div class="topbar-actions">
        <div class="segmented" role="tablist" aria-label="Chuyển chế độ xem">
          <button class="seg-btn active" data-tab="ideas" role="tab" aria-selected="true">
            Ý tưởng <span id="tabIdeasCount" class="seg-count tabular">0</span>
          </button>
          <button class="seg-btn" data-tab="saved" role="tab" aria-selected="false">
            Đã lưu <span id="tabSavedCount" class="seg-count tabular">0</span>
          </button>
          <button class="seg-btn" data-tab="signals" role="tab" aria-selected="false">
            Tín hiệu thô <span id="tabSignalsCount" class="seg-count tabular">0</span>
          </button>
        </div>
        <button id="exportBtn" class="btn">Xuất Shortlist</button>
      </div>
    </div>
  </header>

  <main class="container">
    <section class="kpi-grid" aria-label="Thống kê tổng quan">
      <div class="kpi-card">
        <div>
          <div class="kpi-label">Kèo Đạt Chuẩn v4</div>
          <div id="kpiPassed" class="kpi-value tabular">0</div>
          <div class="kpi-note">Đã qua bài test Tường Top 6</div>
        </div>
        <div class="kpi-icon emerald" aria-hidden="true">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10"/><path d="m9 12 2 2 4-4"/></svg>
        </div>
      </div>

      <div class="kpi-card">
        <div>
          <div class="kpi-label">Android Tường Yếu</div>
          <div id="kpiAndroid" class="kpi-value tabular">0</div>
          <div class="kpi-note">Tường ≤2/6 ≥4.5★ &amp; Cầu lớn</div>
        </div>
        <div class="kpi-icon slate" aria-hidden="true">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><rect width="14" height="20" x="5" y="2" rx="2" ry="2"/><path d="M12 18h.01"/></svg>
        </div>
      </div>

      <div class="kpi-card">
        <div>
          <div class="kpi-label">Chrome Extension</div>
          <div id="kpiExt" class="kpi-value tabular">0</div>
          <div class="kpi-note">Chrome Store ít đối thủ</div>
        </div>
        <div class="kpi-icon indigo" aria-hidden="true">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22v-5"/><path d="M9 8V2"/><path d="M15 8V2"/><path d="M18 8v5a4 4 0 0 1-4 4h-4a4 4 0 0 1-4-4V8Z"/></svg>
        </div>
      </div>

      <div class="kpi-card">
        <div>
          <div class="kpi-label">WebApp SEO / Hybrid</div>
          <div id="kpiWeb" class="kpi-value tabular">0</div>
          <div class="kpi-note">Không cần cạnh tranh CH Play</div>
        </div>
        <div class="kpi-icon blue" aria-hidden="true">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20"/><path d="M2 12h20"/></svg>
        </div>
      </div>

      <div class="kpi-card">
        <div>
          <div class="kpi-label">Bị Wall-Killer Chặn</div>
          <div id="kpiBlocked" class="kpi-value tabular">0</div>
          <div id="kpiSignalsSub" class="kpi-note tabular">Tường đặc / Ít cầu</div>
        </div>
        <div class="kpi-icon rose" aria-hidden="true">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="m4.9 4.9 14.2 14.2"/></svg>
        </div>
      </div>
    </section>

    <section class="filter-panel" aria-label="Bộ lọc tìm kiếm">
      <div class="filter-row">
        <div class="search-wrap">
          <svg class="search-icon" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg>
          <input id="searchInput" class="search-input" type="search" placeholder="Tìm theo tên, Shopee, phạt nguội, dịch màn hình, Chrome extension, WebApp..." />
        </div>

        <select id="wallFilter" class="select-control" aria-label="Lọc theo Wall-Killer">
          <option value="pass_only">Chỉ kèo Đạt Chuẩn (Ẩn Tường đặc &amp; Ít cầu)</option>
          <option value="all">Hiện tất cả (gồm cả kèo bị Wall-Killer chặn)</option>
          <option value="blocked_only">Chỉ xem các kèo bị Wall-Killer chặn</option>
        </select>

        <select id="marketFilter" class="select-control" aria-label="Lọc theo thị trường">
          <option value="all">Mọi thị trường (US + VN)</option>
          <option value="vn">Thị trường Việt Nam</option>
          <option value="global">Quốc tế (Global / US)</option>
        </select>

        <select id="sortSelect" class="select-control" aria-label="Sắp xếp">
          <option value="score_total">Điểm tổng cao nhất</option>
          <option value="score_competition">Cửa vào rộng nhất</option>
          <option value="score_money">Tiềm năng kiếm tiền</option>
          <option value="score_mvp">Làm MVP nhanh nhất</option>
        </select>
      </div>

      <div class="pill-row" id="platPills">
        <button class="filter-pill active" data-plat="all">Tất cả nền tảng</button>
        <button class="filter-pill" data-plat="Android App">Android (Tường yếu)</button>
        <button class="filter-pill" data-plat="iOS -> Android Port">iOS → Android</button>
        <button class="filter-pill" data-plat="Chrome Extension">Chrome Extension</button>
        <button class="filter-pill" data-plat="WebApp / PWA">WebApp / SEO</button>
        <button class="filter-pill" data-plat="Android + Web">Android + Web</button>
        <span id="resultCount" class="result-meta tabular">0 kết quả</span>
      </div>
    </section>

    <section id="ideasSection">
      <div id="ideasGrid" class="ideas-grid"></div>
    </section>

    <section id="signalsSection" class="hidden">
      <div id="signalsList" class="signals-list"></div>
    </section>
  </main>

  <div id="drawerBackdrop" class="drawer-backdrop" role="dialog" aria-modal="true" aria-labelledby="drawerTitle">
    <div class="drawer">
      <div class="drawer-header">
        <div>
          <div id="drawerBadges" class="badges" style="margin-bottom:6px;"></div>
          <h2 id="drawerTitle" class="card-title" style="font-size:18px; cursor:default;"></h2>
          <p id="drawerTagline" class="card-tagline"></p>
        </div>
        <button id="drawerClose" class="icon-btn" aria-label="Đóng bảng chi tiết" title="Đóng (Esc)">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><path d="M18 6 6 18"/><path d="m6 6 12 12"/></svg>
        </button>
      </div>
      <div id="drawerBody" class="drawer-body"></div>
    </div>
  </div>

  <script src="./data.js"></script>
  <script>
    (function () {
      const DATA = window.__IDEA_RADAR_DATA__ || { generated_at: 'Chưa có dữ liệu', stats: {}, ideas: [], signals: [] };
      const STORAGE_KEY = 'idearadar_user_state_v4';
      const loadUserState = () => { try { return JSON.parse(localStorage.getItem(STORAGE_KEY) || '{}'); } catch (e) { return {}; } };
      const saveUserState = (s) => { try { localStorage.setItem(STORAGE_KEY, JSON.stringify(s)); } catch (e) {} };

      let userState = loadUserState();
      let currentTab = 'ideas';
      let selectedPlat = 'all';

      const $ = (id) => document.getElementById(id);
      const esc = (str) => String(str || '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
      const getMeta = (id) => userState[id] || { saved: false, status: 'new', note: '' };
      const setMeta = (id, patch) => { userState[id] = Object.assign(getMeta(id), patch); saveUserState(userState); updateCounts(); };

      function isPassed(idea) {
        const l = (idea.competition_level || '').toLowerCase();
        return !l.includes('tường đặc') && !l.includes('ít người tìm') && !l.includes('sa mạc');
      }

      function compBadgeClass(level) {
        const l = (level || '').toLowerCase();
        if (l.includes('tường đặc')) return 'badge-danger';
        if (l.includes('ít người') || l.includes('sa mạc') || l.includes('cửa mở vừa')) return 'badge-warn';
        if (l.includes('chrome')) return 'badge-ext';
        if (l.includes('webapp')) return 'badge-web';
        return 'badge-pass';
      }

      function proofBoxClass(level) {
        const l = (level || '').toLowerCase();
        if (l.includes('tường đặc')) return 'danger';
        if (l.includes('ít người') || l.includes('cửa mở vừa')) return 'warn';
        if (l.includes('chrome')) return 'ext';
        return '';
      }

      function platBadgeClass(plat) {
        const p = (plat || '').toLowerCase();
        if (p.includes('chrome')) return 'badge-ext';
        if (p.includes('port')) return 'badge-warn';
        if (p.includes('web')) return 'badge-web';
        return 'badge-pass';
      }

      function scoreClass(sc) { return sc >= 82 ? 'score-high' : sc >= 72 ? 'score-mid' : 'score-low'; }

      function updateCounts() {
        const s = DATA.stats || {};
        $('updatedAt').textContent = 'Cập nhật: ' + (DATA.generated_at || 'N/A');
        $('kpiPassed').textContent = s.passed_ideas ?? DATA.ideas.filter(isPassed).length;
        $('kpiAndroid').textContent = s.android_open ?? 0;
        $('kpiExt').textContent = s.chrome_ext ?? 0;
        $('kpiWeb').textContent = s.web_ideas ?? 0;
        $('kpiBlocked').textContent = s.blocked_walls ?? 0;
        $('kpiSignalsSub').textContent = `${DATA.signals.length} tín hiệu thô`;

        $('tabIdeasCount').textContent = DATA.ideas.length;
        $('tabSavedCount').textContent = DATA.ideas.filter((i) => getMeta(i.id).saved).length;
        $('tabSignalsCount').textContent = DATA.signals.length;
      }

      function filterIdeas() {
        const q = $('searchInput').value.trim().toLowerCase();
        const wf = $('wallFilter').value;
        const mf = $('marketFilter').value;
        const sortBy = $('sortSelect').value;

        let list = DATA.ideas.slice();
        if (currentTab === 'saved') list = list.filter((i) => getMeta(i.id).saved);
        if (wf === 'pass_only') list = list.filter(isPassed);
        else if (wf === 'blocked_only') list = list.filter((i) => !isPassed(i));

        if (selectedPlat !== 'all') list = list.filter((i) => i.platform === selectedPlat);
        if (mf === 'vn') list = list.filter((i) => (i.market || '').toLowerCase().includes('việt') || (i.market || '').toLowerCase().includes('vn'));
        else if (mf === 'global') list = list.filter((i) => (i.market || '').toLowerCase().includes('global') || (i.market || '').toLowerCase().includes('us'));

        if (q) {
          list = list.filter((i) => [
            i.title, i.tagline, i.pain_summary, i.clone_strategy, i.competition_level,
            i.competition_proof, i.monetization_model, i.tech_stack, i.source_name,
            (i.aso_seo_keywords || []).join(' '),
          ].join(' ').toLowerCase().includes(q));
        }

        list.sort((a, b) => (Number(b[sortBy]) || 0) - (Number(a[sortBy]) || 0));
        return list;
      }

      function renderAxis(label, val) {
        const pct = Math.min(100, Math.max(0, (Number(val || 0) / 20) * 100));
        return `
          <div class="axis-item">
            <div class="axis-head"><span>${label}</span><strong class="tabular">${val}</strong></div>
            <div class="axis-track"><div class="axis-fill${Number(val || 0) >= 16 ? ' high' : ''}" style="width:${pct}%"></div></div>
          </div>
        `;
      }

      function renderIdeas() {
        const list = filterIdeas();
        $('resultCount').textContent = `${list.length} ý tưởng`;
        const grid = $('ideasGrid');
        if (!list.length) {
          grid.innerHTML = `<div class="empty-state" style="grid-column:1/-1;">Không có ý tưởng nào khớp bộ lọc hiện tại.</div>`;
          return;
        }
        grid.innerHTML = list.map((idea) => {
          const meta = getMeta(idea.id);
          return `
            <article class="idea-card" data-id="${esc(idea.id)}">
              <div class="card-top">
                <div class="badges">
                  <span class="badge ${compBadgeClass(idea.competition_level)}">${esc(idea.competition_level)}</span>
                  <span class="badge ${platBadgeClass(idea.platform)}">${esc(idea.platform)}</span>
                  <span class="badge badge-neutral">${esc(idea.market)}</span>
                </div>
                <div class="score-group">
                  <span class="score-chip tabular ${scoreClass(idea.score_total)}">${idea.score_total}<small>/100</small></span>
                  <button class="icon-btn ${meta.saved ? 'saved' : ''}" data-action="save" data-id="${esc(idea.id)}" aria-label="Lưu ý tưởng">
                    <svg width="16" height="16" viewBox="0 0 24 24" fill="${meta.saved ? 'currentColor' : 'none'}" stroke="currentColor" stroke-width="1.85"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/></svg>
                  </button>
                </div>
              </div>
              <div>
                <h3 class="card-title" data-action="open" data-id="${esc(idea.id)}">${esc(idea.title)}</h3>
                <p class="card-tagline">${esc(idea.tagline)}</p>
              </div>
              ${idea.competition_proof ? `<div class="proof-box ${proofBoxClass(idea.competition_level)}"><div>${esc(idea.competition_proof)}</div></div>` : ''}
              <div class="axes-strip">
                ${renderAxis('Đau', idea.score_pain)}
                ${renderAxis('Tiền', idea.score_money)}
                ${renderAxis('MVP', idea.score_mvp)}
                ${renderAxis('Cửa', idea.score_competition)}
                ${renderAxis('Clone', idea.score_clone)}
              </div>
              <p class="card-pain">${esc(idea.pain_summary)}</p>
              <div class="card-meta-line">
                <div class="meta-row"><strong>Kiếm tiền:</strong> ${esc(idea.monetization_model)}</div>
                <div class="meta-row"><strong>Stack:</strong> ${esc(idea.tech_stack)}</div>
              </div>
              <div class="card-footer">
                <select class="status-select" data-action="status" data-id="${esc(idea.id)}" aria-label="Trạng thái">
                  <option value="new" ${meta.status === 'new' ? 'selected' : ''}>Mới</option>
                  <option value="researching" ${meta.status === 'researching' ? 'selected' : ''}>Đang nghiên cứu</option>
                  <option value="building" ${meta.status === 'building' ? 'selected' : ''}>Chốt làm MVP</option>
                  <option value="skip" ${meta.status === 'skip' ? 'selected' : ''}>Bỏ qua</option>
                </select>
                <div class="footer-actions">
                  ${idea.source_url ? `<a class="btn" href="${esc(idea.source_url)}" target="_blank" rel="noopener noreferrer">Nguồn</a>` : ''}
                  <button class="btn btn-primary" data-action="open" data-id="${esc(idea.id)}">Xem Blueprint</button>
                </div>
              </div>
            </article>
          `;
        }).join('');
      }

      function renderSignals() {
        const q = $('searchInput').value.trim().toLowerCase();
        const mf = $('marketFilter').value;
        let list = DATA.signals.slice();
        if (mf === 'vn') list = list.filter((s) => (s.market || '').toUpperCase() === 'VN');
        if (mf === 'global') list = list.filter((s) => (s.market || '').toUpperCase() === 'US');
        if (q) list = list.filter((s) => (s.title + ' ' + s.summary + ' ' + s.source_name).toLowerCase().includes(q));
        $('resultCount').textContent = `${list.length} tín hiệu thô`;
        const box = $('signalsList');
        if (!list.length) { box.innerHTML = `<div class="empty-state">Không có tín hiệu nào khớp.</div>`; return; }
        box.innerHTML = list.map((s) => `
          <div class="signal-row">
            <div class="signal-head">
              <div class="badges">
                <span class="badge ${platBadgeClass(s.platform_hint)}">${esc(s.platform_hint)}</span>
                <span class="badge badge-neutral">${esc(s.source_name)}</span>
                <span class="badge badge-neutral">${esc(s.market)}</span>
              </div>
              <span class="badge badge-neutral tabular">Signal: ${Math.round(s.engagement_score || 0)}</span>
            </div>
            <a class="signal-title" href="${esc(s.url || '#')}" target="_blank" rel="noopener noreferrer">${esc(s.title)}</a>
            <p class="signal-summary">${esc(s.summary)}</p>
          </div>
        `).join('');
      }

      function openDrawer(id) {
        const idea = DATA.ideas.find((i) => i.id === id);
        if (!idea) return;
        const meta = getMeta(id);
        $('drawerBadges').innerHTML = `
          <span class="badge ${compBadgeClass(idea.competition_level)}">${esc(idea.competition_level)}</span>
          <span class="badge ${platBadgeClass(idea.platform)}">${esc(idea.platform)}</span>
          <span class="score-chip tabular ${scoreClass(idea.score_total)}" style="padding:2px 8px;font-size:13px;">${idea.score_total}/100</span>
        `;
        $('drawerTitle').textContent = idea.title;
        $('drawerTagline').textContent = idea.tagline;
        const quotesHtml = (idea.customer_quotes || []).length ? `<ul class="quote-list">${idea.customer_quotes.map((q) => `<li>"${esc(q)}"</li>`).join('')}</ul>` : '';
        const mvpHtml = (idea.mvp_features || []).length ? `<ol class="mvp-list">${idea.mvp_features.map((f) => `<li>${esc(f)}</li>`).join('')}</ol>` : '';
        const kwHtml = (idea.aso_seo_keywords || []).length ? `<div class="kw-wrap">${idea.aso_seo_keywords.map((k) => `<span class="kw-chip">${esc(k)}</span>`).join('')}</div>` : '';

        $('drawerBody').innerHTML = `
          ${idea.competition_proof ? `<div class="proof-box ${proofBoxClass(idea.competition_level)}"><div><strong>Kiểm chứng Wall-Killer v4:</strong> ${esc(idea.competition_proof)}</div></div>` : ''}
          <div class="axes-strip">
            ${renderAxis('Đau', idea.score_pain)}${renderAxis('Tiền', idea.score_money)}
            ${renderAxis('MVP', idea.score_mvp)}${renderAxis('Cửa', idea.score_competition)}${renderAxis('Clone', idea.score_clone)}
          </div>
          <div class="detail-section"><h4>Nỗi đau &amp; Bằng chứng</h4><p>${esc(idea.pain_summary)}</p>${quotesHtml}</div>
          <div class="detail-section"><h4>Chiến lược thắng &amp; kéo user</h4><p>${esc(idea.clone_strategy)}</p></div>
          <div class="detail-section"><h4>MVP 5–14 ngày</h4>${mvpHtml}</div>
          <div class="detail-section"><h4>Kiếm tiền &amp; Tech Stack</h4><p style="margin-bottom:6px;"><strong>Kiếm tiền:</strong> ${esc(idea.monetization_model)}</p><p><strong>Stack:</strong> ${esc(idea.tech_stack)}</p></div>
          <div class="detail-section"><h4>Từ khóa ASO / SEO</h4>${kwHtml}</div>
          <div class="detail-section"><h4>Rủi ro &amp; Cách né</h4><p>${esc(idea.risks)}</p></div>
          <div class="detail-section"><h4>Ghi chú cá nhân</h4><textarea id="drawerNote" class="notes-area">${esc(meta.note || '')}</textarea></div>
          <div style="display:flex; gap:10px; flex-wrap:wrap;">
            ${idea.source_url ? `<a class="btn btn-primary" href="${esc(idea.source_url)}" target="_blank" rel="noopener noreferrer">Mở nguồn gốc</a>` : ''}
            <button id="drawerSaveBtn" class="btn">${meta.saved ? 'Bỏ khỏi Shortlist' : 'Lưu vào Shortlist'}</button>
          </div>
        `;
        $('drawerNote').addEventListener('input', (e) => setMeta(id, { note: e.target.value }));
        $('drawerSaveBtn').addEventListener('click', () => {
          const cur = getMeta(id).saved; setMeta(id, { saved: !cur });
          $('drawerSaveBtn').textContent = !cur ? 'Bỏ khỏi Shortlist' : 'Lưu vào Shortlist'; render();
        });
        $('drawerBackdrop').classList.add('open');
      }

      const closeDrawer = () => $('drawerBackdrop').classList.remove('open');
      function render() {
        updateCounts();
        const isSig = currentTab === 'signals';
        $('ideasSection').classList.toggle('hidden', isSig);
        $('signalsSection').classList.toggle('hidden', !isSig);
        $('platPills').querySelectorAll('.filter-pill').forEach((b) => { b.style.display = isSig ? 'none' : ''; });
        if (isSig) renderSignals(); else renderIdeas();
      }

      document.querySelectorAll('.seg-btn').forEach((b) => b.addEventListener('click', () => {
        document.querySelectorAll('.seg-btn').forEach((x) => { x.classList.remove('active'); x.setAttribute('aria-selected', 'false'); });
        b.classList.add('active'); b.setAttribute('aria-selected', 'true'); currentTab = b.dataset.tab; render();
      }));
      $('platPills').addEventListener('click', (e) => {
        const p = e.target.closest('.filter-pill'); if (!p) return;
        $('platPills').querySelectorAll('.filter-pill').forEach((x) => x.classList.remove('active'));
        p.classList.add('active'); selectedPlat = p.dataset.plat; render();
      });
      ['searchInput', 'wallFilter', 'marketFilter', 'sortSelect'].forEach((id) => {
        $(id).addEventListener('input', render); $(id).addEventListener('change', render);
      });
      $('ideasGrid').addEventListener('click', (e) => {
        const s = e.target.closest('[data-action="save"]');
        if (s) { setMeta(s.dataset.id, { saved: !getMeta(s.dataset.id).saved }); render(); return; }
        const o = e.target.closest('[data-action="open"]'); if (o) openDrawer(o.dataset.id);
      });
      $('ideasGrid').addEventListener('change', (e) => {
        const sel = e.target.closest('[data-action="status"]'); if (sel) setMeta(sel.dataset.id, { status: sel.value });
      });
      $('drawerClose').addEventListener('click', closeDrawer);
      $('drawerBackdrop').addEventListener('click', (e) => { if (e.target === $('drawerBackdrop')) closeDrawer(); });
      document.addEventListener('keydown', (e) => { if (e.key === 'Escape') closeDrawer(); });
      $('exportBtn').addEventListener('click', () => {
        const saved = DATA.ideas.filter((i) => getMeta(i.id).saved);
        const target = saved.length ? saved : DATA.ideas.filter(isPassed).slice(0, 12);
        const lines = [`# Shortlist IdeaRadar v4 (${DATA.generated_at})`, '', ...target.map((i, idx) =>
          `## ${idx + 1}. ${i.title} (${i.score_total}/100 — ${i.competition_level})\n- **Nền tảng:** ${i.platform} | **Thị trường:** ${i.market}\n- **Kiểm chứng:** ${i.competition_proof}\n- **Chiến lược:** ${i.clone_strategy}\n- **MVP:** ${(i.mvp_features || []).join(' · ')}\n- **Kiếm tiền:** ${i.monetization_model}\n`
        )].join('\n');
        const a = document.createElement('a');
        a.href = URL.createObjectURL(new Blob([lines], { type: 'text/markdown;charset=utf-8' }));
        a.download = `idearadar-v4-${new Date().toISOString().slice(0, 10)}.md`; a.click();
      });
      render();
    })();
  </script>
</body>
</html>
"""
