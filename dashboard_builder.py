"""Builds daily Markdown reports and the static Light Mode Idea Hub Web Dashboard (docs/index.html + docs/data.js)."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from config import DOCS_DIR, REPORTS_DIR


def build_markdown_report(
    ideas: list[dict[str, Any]],
    signals_count: int,
    new_signals_count: int,
    run_date_str: str | None = None,
) -> tuple[Path, Path]:
    """Write daily Markdown digest reports/YYYY-MM-DD.md and reports/LATEST.md."""
    now_utc = datetime.now(timezone.utc)
    date_slug = run_date_str or now_utc.strftime("%Y-%m-%d")
    report_path = REPORTS_DIR / f"{date_slug}.md"
    latest_path = REPORTS_DIR / "LATEST.md"

    android_ideas = [
        i for i in ideas if "android" in i.get("platform", "").lower() or "port" in i.get("platform", "").lower()
    ]
    web_ideas = [i for i in ideas if i not in android_ideas]
    top_ideas = ideas[:20]

    lines: list[str] = [
        f"# Báo Cáo Săn Ý Tưởng Android & WebApp — {date_slug}",
        "",
        f"- **Thời gian cập nhật (UTC):** `{now_utc.strftime('%Y-%m-%d %H:%M UTC')}`",
        f"- **Tín hiệu quét phiên này:** `{signals_count}` (mới: `{new_signals_count}`)",
        f"- **Tổng ý tưởng trong kho:** `{len(ideas)}` (Android ưu tiên: `{len(android_ideas)}` | WebApp/PWA: `{len(web_ideas)}`)",
        "",
        "---",
        "",
        "## Top Ý Tưởng Nổi Bật (Xếp theo tổng điểm /100)",
        "",
        "| # | Điểm | Nền tảng | Thị trường | Ý tưởng | Loại cơ hội | Nguồn |",
        "|---:|---:|---|---|---|---|---|",
    ]

    for idx, idea in enumerate(top_ideas, start=1):
        title_clean = idea["title"].replace("|", "-")
        src_link = f"[{idea['source_name']}]({idea['source_url']})" if idea.get("source_url") else idea["source_name"]
        lines.append(
            f"| {idx} | **{idea['score_total']}** | {idea['platform']} | {idea['market']} | {title_clean} | {idea['opportunity_type']} | {src_link} |"
        )

    lines.extend(["", "---", "", "## Chi Tiết Blueprint Top 12 Ý Tưởng", ""])

    for idx, idea in enumerate(top_ideas[:12], start=1):
        lines.append(f"### {idx}. {idea['title']} — `{idea['score_total']}/100`")
        if idea.get("tagline"):
            lines.append(f"> {idea['tagline']}")
        lines.append("")
        lines.append(
            f"- **Nền tảng:** `{idea['platform']}` | **Cơ hội:** `{idea['opportunity_type']}` | "
            f"**Thị trường:** `{idea['market']}`"
        )
        lines.append(
            f"- **Điểm thành phần (/20):** Pain `{idea['score_pain']}` · Tiền `{idea['score_money']}` · "
            f"MVP nhanh `{idea['score_mvp']}` · Khe cạnh tranh `{idea['score_competition']}` · Clone `{idea['score_clone']}`"
        )
        if idea.get("source_url"):
            lines.append(f"- **Nguồn gốc:** [{idea['source_name']}]({idea['source_url']})")
        if idea.get("pain_summary"):
            lines.append(f"- **Nỗi đau thực tế:** {idea['pain_summary']}")
        if idea.get("customer_quotes"):
            quotes = "; ".join(f'"{q}"' for q in idea["customer_quotes"][:3])
            lines.append(f"- **Trích dẫn khách hàng:** {quotes}")
        if idea.get("clone_strategy"):
            lines.append(f"- **Chiến lược Clone & Cải tiến:** {idea['clone_strategy']}")
        if idea.get("mvp_features"):
            lines.append("- **Tính năng MVP (7–14 ngày):** " + " · ".join(idea["mvp_features"]))
        if idea.get("monetization_model"):
            lines.append(f"- **Mô hình kiếm tiền:** {idea['monetization_model']}")
        if idea.get("tech_stack"):
            lines.append(f"- **Tech Stack gợi ý:** `{idea['tech_stack']}`")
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
    """Export JSON/JS data bundle and render docs/index.html (works via file:// and GitHub Pages)."""
    now_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    payload = {
        "generated_at": now_utc,
        "stats": {
            "total_ideas": len(ideas),
            "android_ideas": sum(
                1 for i in ideas if "android" in i.get("platform", "").lower() or "port" in i.get("platform", "").lower()
            ),
            "ios_ports": sum(1 for i in ideas if "port" in i.get("platform", "").lower()),
            "web_ideas": sum(1 for i in ideas if "web" in i.get("platform", "").lower()),
            "vn_ideas": sum(1 for i in ideas if "việt" in i.get("market", "").lower() or "vn" in i.get("market", "").lower()),
            "top_score": max((int(i.get("score_total", 0)) for i in ideas), default=0),
            "total_signals": len(recent_signals),
        },
        "ideas": ideas,
        "signals": recent_signals,
        "runs": run_history,
    }

    json_str = json.dumps(payload, ensure_ascii=False, indent=2)
    (DOCS_DIR / "data.json").write_text(json_str, encoding="utf-8")
    # Escape </script> defensively for inline/js safety
    safe_js = json_str.replace("</", "<\\/")
    (DOCS_DIR / "data.js").write_text(f"window.__IDEA_RADAR_DATA__ = {safe_js};\n", encoding="utf-8")

    html_path = DOCS_DIR / "index.html"
    html_path.write_text(DASHBOARD_HTML, encoding="utf-8")
    # Ensure GitHub Pages serves static files directly without Jekyll processing
    (DOCS_DIR / ".nojekyll").write_text("", encoding="utf-8")
    return html_path


DASHBOARD_HTML = r"""<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>IdeaRadar — Săn Ý Tưởng App Android &amp; WebApp</title>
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
      --shadow-card: 0 1px 2px rgba(15, 23, 42, 0.04), 0 4px 12px rgba(15, 23, 42, 0.03);
      --shadow-elevated: 0 10px 30px rgba(15, 23, 42, 0.12), 0 2px 8px rgba(15, 23, 42, 0.06);
      --radius-lg: 14px;
      --radius-md: 10px;
      --radius-sm: 8px;
    }

    *, *::before, *::after { box-sizing: border-box; }

    html, body {
      margin: 0;
      padding: 0;
      background-color: var(--bg);
      color: var(--ink);
      font-family: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      font-size: 14px;
      line-height: 1.48;
      -webkit-font-smoothing: antialiased;
      overflow-x: hidden;
    }

    :focus-visible {
      outline: 2px solid var(--primary);
      outline-offset: 2px;
    }

    button, input, select, textarea {
      font-family: inherit;
      font-size: inherit;
    }

    .tabular { font-variant-numeric: tabular-nums; }

    /* Header */
    .topbar {
      position: sticky;
      top: 0;
      z-index: 30;
      background-color: rgba(255, 255, 255, 0.92);
      backdrop-filter: blur(10px);
      border-bottom: 1px solid var(--border);
    }

    .topbar-inner {
      max-width: 1360px;
      margin: 0 auto;
      padding: 12px 20px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      flex-wrap: wrap;
    }

    .brand {
      display: flex;
      align-items: center;
      gap: 12px;
    }

    .brand-icon {
      width: 38px;
      height: 38px;
      border-radius: 10px;
      background-color: var(--primary);
      color: #FFFFFF;
      display: grid;
      place-items: center;
      flex-shrink: 0;
      box-shadow: 0 2px 6px rgba(37, 99, 235, 0.25);
    }

    .brand-title {
      margin: 0;
      font-size: 16px;
      font-weight: 700;
      letter-spacing: -0.015em;
      color: var(--ink);
      line-height: 1.2;
    }

    .brand-sub {
      font-size: 12px;
      color: var(--muted);
      margin-top: 2px;
      display: flex;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
    }

    .live-pill {
      display: inline-flex;
      align-items: center;
      gap: 5px;
      font-size: 11px;
      font-weight: 600;
      padding: 2px 8px;
      border-radius: 999px;
      background-color: var(--emerald-soft);
      color: var(--emerald-ink);
    }

    .live-dot {
      width: 6px;
      height: 6px;
      border-radius: 50%;
      background-color: var(--emerald);
    }

    .topbar-actions {
      display: flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
    }

    /* Segmented control */
    .segmented {
      display: inline-flex;
      background-color: var(--surface-subtle);
      border: 1px solid var(--border);
      border-radius: var(--radius-md);
      padding: 3px;
      gap: 2px;
    }

    .seg-btn {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      border: none;
      background: transparent;
      color: var(--ink-2);
      font-weight: 600;
      font-size: 13px;
      padding: 7px 12px;
      border-radius: 7px;
      cursor: pointer;
      min-height: 36px;
      transition: background-color 150ms ease, color 150ms ease;
    }

    .seg-btn:hover { color: var(--ink); background-color: rgba(15, 23, 42, 0.04); }
    .seg-btn.active {
      background-color: var(--surface);
      color: var(--primary);
      box-shadow: 0 1px 2px rgba(15, 23, 42, 0.08);
    }

    .seg-count {
      font-size: 11px;
      font-weight: 600;
      padding: 1px 6px;
      border-radius: 999px;
      background-color: var(--surface-hover);
      color: var(--muted);
    }
    .seg-btn.active .seg-count {
      background-color: var(--primary-soft);
      color: var(--primary);
    }

    .btn {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
      border-radius: var(--radius-sm);
      font-weight: 600;
      font-size: 13px;
      padding: 8px 13px;
      min-height: 38px;
      cursor: pointer;
      text-decoration: none;
      border: 1px solid var(--border);
      background-color: var(--surface);
      color: var(--ink-2);
      transition: background-color 150ms ease, border-color 150ms ease, color 150ms ease;
    }

    .btn:hover { background-color: var(--surface-hover); border-color: var(--border-strong); color: var(--ink); }
    .btn-primary {
      background-color: var(--primary);
      border-color: var(--primary);
      color: #FFFFFF;
    }
    .btn-primary:hover { background-color: var(--primary-hover); border-color: var(--primary-hover); color: #FFFFFF; }

    /* Container */
    .container {
      max-width: 1360px;
      margin: 0 auto;
      padding: 20px;
    }

    /* KPI Strip */
    .kpi-grid {
      display: grid;
      grid-template-columns: repeat(5, minmax(0, 1fr));
      gap: 12px;
      margin-bottom: 18px;
    }

    .kpi-card {
      background-color: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius-lg);
      padding: 14px 16px;
      box-shadow: var(--shadow-card);
      display: flex;
      align-items: flex-start;
      justify-content: space-between;
      gap: 10px;
    }

    .kpi-label {
      font-size: 12px;
      font-weight: 500;
      color: var(--muted);
      margin-bottom: 4px;
    }

    .kpi-value {
      font-size: 24px;
      font-weight: 700;
      letter-spacing: -0.02em;
      color: var(--ink);
      line-height: 1.15;
    }

    .kpi-note {
      font-size: 11px;
      color: var(--muted);
      margin-top: 4px;
    }

    .kpi-icon {
      width: 34px;
      height: 34px;
      border-radius: 9px;
      display: grid;
      place-items: center;
      flex-shrink: 0;
    }

    .kpi-icon.blue { background-color: var(--primary-soft); color: var(--primary); }
    .kpi-icon.emerald { background-color: var(--emerald-soft); color: var(--emerald); }
    .kpi-icon.amber { background-color: var(--amber-soft); color: var(--amber); }
    .kpi-icon.rose { background-color: var(--rose-soft); color: var(--rose); }
    .kpi-icon.slate { background-color: var(--surface-hover); color: var(--ink-2); }

    /* Filter panel */
    .filter-panel {
      background-color: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius-lg);
      padding: 14px 16px;
      box-shadow: var(--shadow-card);
      margin-bottom: 18px;
      display: flex;
      flex-direction: column;
      gap: 12px;
    }

    .filter-row {
      display: flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
    }

    .search-wrap {
      position: relative;
      flex: 1 1 280px;
      min-width: 200px;
    }

    .search-icon {
      position: absolute;
      left: 11px;
      top: 50%;
      transform: translateY(-50%);
      color: var(--muted);
      pointer-events: none;
    }

    .search-input {
      width: 100%;
      min-height: 38px;
      padding: 8px 12px 8px 34px;
      border-radius: var(--radius-sm);
      border: 1px solid var(--border);
      background-color: var(--surface-subtle);
      color: var(--ink);
      transition: border-color 150ms ease, background-color 150ms ease;
    }

    .search-input:focus {
      background-color: var(--surface);
      border-color: var(--primary);
      outline: none;
    }

    .select-control {
      min-height: 38px;
      padding: 7px 10px;
      border-radius: var(--radius-sm);
      border: 1px solid var(--border);
      background-color: var(--surface-subtle);
      color: var(--ink-2);
      font-weight: 500;
      cursor: pointer;
    }

    .pill-row {
      display: flex;
      align-items: center;
      gap: 6px;
      flex-wrap: wrap;
    }

    .filter-pill {
      border: 1px solid var(--border);
      background-color: var(--surface-subtle);
      color: var(--ink-2);
      border-radius: 999px;
      padding: 6px 12px;
      min-height: 34px;
      font-size: 12.5px;
      font-weight: 600;
      cursor: pointer;
      transition: background-color 150ms ease, border-color 150ms ease, color 150ms ease;
    }

    .filter-pill:hover { border-color: var(--border-strong); color: var(--ink); }
    .filter-pill.active {
      background-color: var(--primary-soft);
      border-color: var(--primary-border);
      color: var(--primary);
    }

    .result-meta {
      margin-left: auto;
      font-size: 12.5px;
      color: var(--muted);
      font-weight: 500;
    }

    /* Idea Cards Grid */
    .ideas-grid {
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 16px;
    }

    .idea-card {
      background-color: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius-lg);
      padding: 18px 20px;
      box-shadow: var(--shadow-card);
      display: flex;
      flex-direction: column;
      gap: 12px;
      transition: border-color 150ms ease, transform 150ms ease;
    }

    .idea-card:hover {
      border-color: var(--primary-border);
      transform: translateY(-1px);
    }

    .card-top {
      display: flex;
      align-items: flex-start;
      justify-content: space-between;
      gap: 10px;
    }

    .badges {
      display: flex;
      align-items: center;
      gap: 6px;
      flex-wrap: wrap;
    }

    .badge {
      display: inline-flex;
      align-items: center;
      gap: 4px;
      font-size: 11.5px;
      font-weight: 600;
      padding: 3px 8px;
      border-radius: 6px;
      border: 1px solid transparent;
      white-space: nowrap;
    }

    .badge-android { background-color: var(--emerald-soft); color: var(--emerald-ink); border-color: #A7F3D0; }
    .badge-port { background-color: var(--amber-soft); color: var(--amber-ink); border-color: #FDE68A; }
    .badge-web { background-color: var(--primary-soft); color: var(--primary); border-color: var(--primary-border); }
    .badge-hybrid { background-color: #EEF2FF; color: #3730A3; border-color: #C7D2FE; }
    .badge-neutral { background-color: var(--surface-hover); color: var(--ink-2); border-color: var(--border); }
    .badge-rose { background-color: var(--rose-soft); color: var(--rose-ink); border-color: #FECDD3; }

    .score-group {
      display: flex;
      align-items: center;
      gap: 6px;
      flex-shrink: 0;
    }

    .score-chip {
      display: inline-flex;
      align-items: baseline;
      gap: 2px;
      padding: 4px 10px;
      border-radius: 8px;
      font-weight: 700;
      font-size: 15px;
    }

    .score-high { background-color: var(--emerald-soft); color: var(--emerald-ink); }
    .score-mid { background-color: var(--primary-soft); color: var(--primary); }
    .score-low { background-color: var(--surface-hover); color: var(--ink-2); }
    .score-chip small { font-size: 11px; font-weight: 500; opacity: 0.75; }

    .icon-btn {
      width: 36px;
      height: 36px;
      border-radius: 8px;
      border: 1px solid var(--border);
      background-color: var(--surface);
      color: var(--muted);
      display: grid;
      place-items: center;
      cursor: pointer;
      transition: background-color 150ms ease, color 150ms ease, border-color 150ms ease;
    }

    .icon-btn:hover { background-color: var(--surface-hover); color: var(--ink); }
    .icon-btn.saved {
      background-color: var(--amber-soft);
      border-color: #FDE68A;
      color: var(--amber);
    }

    .card-title {
      margin: 0;
      font-size: 16px;
      font-weight: 700;
      letter-spacing: -0.015em;
      color: var(--ink);
      line-height: 1.32;
      cursor: pointer;
    }

    .card-title:hover { color: var(--primary); }

    .card-tagline {
      margin: 3px 0 0 0;
      font-size: 13px;
      color: var(--ink-2);
    }

    .card-pain {
      margin: 0;
      font-size: 13px;
      color: var(--muted);
      display: -webkit-box;
      -webkit-line-clamp: 3;
      -webkit-box-orient: vertical;
      overflow: hidden;
    }

    /* 5-axis mini meter */
    .axes-strip {
      display: grid;
      grid-template-columns: repeat(5, minmax(0, 1fr));
      gap: 8px;
      padding: 10px 12px;
      border-radius: var(--radius-md);
      background-color: var(--surface-subtle);
      border: 1px solid var(--border);
    }

    .axis-item { display: flex; flex-direction: column; gap: 4px; }
    .axis-head {
      display: flex;
      justify-content: space-between;
      font-size: 11px;
      color: var(--muted);
      font-weight: 500;
    }
    .axis-head strong { color: var(--ink); font-weight: 700; }
    .axis-track {
      height: 5px;
      border-radius: 999px;
      background-color: #E2E8F0;
      overflow: hidden;
    }
    .axis-fill {
      height: 100%;
      border-radius: 999px;
      background-color: var(--primary);
    }
    .axis-fill.high { background-color: var(--emerald); }

    .card-meta-line {
      display: flex;
      flex-direction: column;
      gap: 6px;
      font-size: 12.5px;
      color: var(--ink-2);
    }

    .card-meta-line .meta-row { display: flex; align-items: flex-start; gap: 7px; }
    .card-meta-line svg { flex-shrink: 0; margin-top: 2px; color: var(--muted); }
    .card-meta-line strong { color: var(--ink); font-weight: 600; }

    .card-footer {
      margin-top: auto;
      padding-top: 10px;
      border-top: 1px solid var(--border);
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      flex-wrap: wrap;
    }

    .status-select {
      min-height: 34px;
      padding: 4px 8px;
      border-radius: 7px;
      border: 1px solid var(--border);
      background-color: var(--surface-subtle);
      color: var(--ink-2);
      font-size: 12px;
      font-weight: 600;
      cursor: pointer;
    }

    .footer-actions {
      display: flex;
      align-items: center;
      gap: 6px;
    }

    /* Raw Signals list */
    .signals-list {
      display: flex;
      flex-direction: column;
      gap: 10px;
    }

    .signal-row {
      background-color: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius-md);
      padding: 14px 16px;
      box-shadow: var(--shadow-card);
      display: flex;
      flex-direction: column;
      gap: 6px;
    }

    .signal-head {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      flex-wrap: wrap;
    }

    .signal-title {
      font-weight: 600;
      color: var(--ink);
      text-decoration: none;
      font-size: 14px;
    }

    .signal-title:hover { color: var(--primary); text-decoration: underline; }

    .signal-summary {
      margin: 0;
      font-size: 13px;
      color: var(--ink-2);
      word-break: break-word;
    }

    /* Detail Drawer */
    .drawer-backdrop {
      position: fixed;
      inset: 0;
      background-color: rgba(15, 23, 42, 0.42);
      z-index: 50;
      display: none;
      justify-content: flex-end;
    }

    .drawer-backdrop.open { display: flex; }

    .drawer {
      width: min(680px, 100vw);
      height: 100%;
      background-color: var(--surface);
      box-shadow: var(--shadow-elevated);
      display: flex;
      flex-direction: column;
      overflow: hidden;
    }

    .drawer-header {
      padding: 16px 20px;
      border-bottom: 1px solid var(--border);
      display: flex;
      align-items: flex-start;
      justify-content: space-between;
      gap: 12px;
      background-color: var(--surface);
    }

    .drawer-body {
      padding: 20px;
      overflow-y: auto;
      display: flex;
      flex-direction: column;
      gap: 16px;
    }

    .detail-section {
      background-color: var(--surface-subtle);
      border: 1px solid var(--border);
      border-radius: var(--radius-md);
      padding: 14px 16px;
    }

    .detail-section h4 {
      margin: 0 0 8px 0;
      font-size: 12.5px;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.03em;
      color: var(--muted);
      display: flex;
      align-items: center;
      gap: 6px;
    }

    .detail-section p { margin: 0; color: var(--ink); font-size: 13.5px; }

    .quote-list {
      margin: 8px 0 0 0;
      padding: 0;
      list-style: none;
      display: flex;
      flex-direction: column;
      gap: 6px;
    }

    .quote-list li {
      font-size: 13px;
      color: var(--ink-2);
      background-color: var(--surface);
      border-left: 3px solid var(--amber);
      padding: 8px 10px;
      border-radius: 0 6px 6px 0;
    }

    .mvp-list {
      margin: 0;
      padding-left: 18px;
      display: flex;
      flex-direction: column;
      gap: 5px;
      color: var(--ink);
      font-size: 13.5px;
    }

    .kw-wrap {
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
    }

    .kw-chip {
      font-size: 12px;
      font-weight: 600;
      padding: 4px 9px;
      border-radius: 6px;
      background-color: var(--surface);
      border: 1px solid var(--border);
      color: var(--ink-2);
    }

    .notes-area {
      width: 100%;
      min-height: 82px;
      padding: 10px 12px;
      border-radius: var(--radius-sm);
      border: 1px solid var(--border);
      background-color: var(--surface);
      color: var(--ink);
      resize: vertical;
    }

    .empty-state {
      background-color: var(--surface);
      border: 1px dashed var(--border-strong);
      border-radius: var(--radius-lg);
      padding: 42px 20px;
      text-align: center;
      color: var(--muted);
    }

    .hidden { display: none !important; }

    @media (max-width: 1080px) {
      .kpi-grid { grid-template-columns: repeat(3, minmax(0, 1fr)); }
      .ideas-grid { grid-template-columns: 1fr; }
    }

    @media (max-width: 720px) {
      .topbar-inner { padding: 10px 14px; }
      .container { padding: 14px; }
      .kpi-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px; }
      .kpi-value { font-size: 20px; }
      .axes-strip { grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 8px; padding: 9px 10px; }
      .axis-head { font-size: 10px; gap: 2px; }
      .seg-btn { padding: 7px 9px; font-size: 12px; }
    }

    @media (prefers-reduced-motion: reduce) {
      *, *::before, *::after { transition: none !important; }
    }
  </style>
</head>
<body>
  <header class="topbar">
    <div class="topbar-inner">
      <div class="brand">
        <div class="brand-icon" aria-hidden="true">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round">
            <path d="M19.07 4.93A10 10 0 0 0 6.99 3.34"/>
            <path d="M4 6h.01"/>
            <path d="M2.29 9.62A10 10 0 1 0 21.31 8.35"/>
            <path d="M16.24 7.76A6 6 0 1 0 8.23 16.67"/>
            <path d="M12 18h.01"/>
            <path d="M17.99 11.66A6 6 0 0 1 15.77 16.67"/>
            <circle cx="12" cy="12" r="2"/>
            <path d="m13.41 10.59 5.66-5.66"/>
          </svg>
        </div>
        <div>
          <h1 class="brand-title">IdeaRadar — Android &amp; WebApp</h1>
          <div class="brand-sub">
            <span class="live-pill"><span class="live-dot"></span>Auto Bot Suite</span>
            <span id="updatedAt" class="tabular">Đang tải dữ liệu...</span>
          </div>
        </div>
      </div>

      <div class="topbar-actions">
        <div class="segmented" role="tablist" aria-label="Chuyển chế độ xem">
          <button class="seg-btn active" data-tab="ideas" role="tab" aria-selected="true">
            <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><path d="M15 14c.2-1 .7-1.7 1.5-2.5 1-.9 1.5-2.2 1.5-3.5A6 6 0 0 0 6 8c0 1 .2 2.2 1.5 3.5.7.7 1.3 1.5 1.5 2.5"/><path d="M9 18h6"/><path d="M10 22h4"/></svg>
            Ý tưởng AI
            <span id="tabIdeasCount" class="seg-count tabular">0</span>
          </button>
          <button class="seg-btn" data-tab="saved" role="tab" aria-selected="false">
            <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/></svg>
            Đã lưu
            <span id="tabSavedCount" class="seg-count tabular">0</span>
          </button>
          <button class="seg-btn" data-tab="signals" role="tab" aria-selected="false">
            <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"/></svg>
            Tín hiệu thô
            <span id="tabSignalsCount" class="seg-count tabular">0</span>
          </button>
        </div>

        <button id="exportBtn" class="btn" title="Xuất danh sách ý tưởng đã lưu ra file Markdown">
          <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg>
          Xuất Shortlist
        </button>
      </div>
    </div>
  </header>

  <main class="container">
    <!-- KPI Strip -->
    <section class="kpi-grid" aria-label="Thống kê tổng quan">
      <div class="kpi-card">
        <div>
          <div class="kpi-label">Tổng ý tưởng AI</div>
          <div id="kpiTotal" class="kpi-value tabular">0</div>
          <div class="kpi-note">Đã lọc &amp; chấm 5 trục</div>
        </div>
        <div class="kpi-icon blue" aria-hidden="true">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2v4"/><path d="m16.2 7.8 2.9-2.9"/><path d="M18 12h4"/><path d="m16.2 16.2 2.9 2.9"/><path d="M12 18v4"/><path d="m4.9 19.1 2.9-2.9"/><path d="M2 12h4"/><path d="m4.9 4.9 2.9 2.9"/></svg>
        </div>
      </div>

      <div class="kpi-card">
        <div>
          <div class="kpi-label">Ưu tiên Android</div>
          <div id="kpiAndroid" class="kpi-value tabular">0</div>
          <div class="kpi-note">App Utility / Offline / IAP</div>
        </div>
        <div class="kpi-icon emerald" aria-hidden="true">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><rect width="14" height="20" x="5" y="2" rx="2" ry="2"/><path d="M12 18h.01"/></svg>
        </div>
      </div>

      <div class="kpi-card">
        <div>
          <div class="kpi-label">Kèo Port iOS → Android</div>
          <div id="kpiPorts" class="kpi-value tabular">0</div>
          <div class="kpi-note">Hot trên iOS, yếu/thiếu Play</div>
        </div>
        <div class="kpi-icon amber" aria-hidden="true">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><path d="m17 2 4 4-4 4"/><path d="M3 11v-1a4 4 0 0 1 4-4h14"/><path d="m7 22-4-4 4-4"/><path d="M21 13v1a4 4 0 0 1-4 4H3"/></svg>
        </div>
      </div>

      <div class="kpi-card">
        <div>
          <div class="kpi-label">WebApp &amp; Cross-Platform</div>
          <div id="kpiWeb" class="kpi-value tabular">0</div>
          <div class="kpi-note">Tool SEO / PWA / Micro-SaaS</div>
        </div>
        <div class="kpi-icon slate" aria-hidden="true">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20"/><path d="M2 12h20"/></svg>
        </div>
      </div>

      <div class="kpi-card">
        <div>
          <div class="kpi-label">Điểm cao nhất</div>
          <div id="kpiTopScore" class="kpi-value tabular">0</div>
          <div id="kpiSignalsSub" class="kpi-note tabular">0 tín hiệu thô</div>
        </div>
        <div class="kpi-icon rose" aria-hidden="true">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><path d="M6 9H4.5a2.5 2.5 0 0 1 0-5H6"/><path d="M18 9h1.5a2.5 2.5 0 0 0 0-5H18"/><path d="M4 22h16"/><path d="M10 14.66V17c0 .55-.47.98-.97 1.21C7.85 18.75 7 20.24 7 22"/><path d="M14 14.66V17c0 .55.47.98.97 1.21C16.15 18.75 17 20.24 17 22"/><path d="M18 2H6v7a6 6 0 0 0 12 0V2Z"/></svg>
        </div>
      </div>
    </section>

    <!-- Filter Panel -->
    <section class="filter-panel" aria-label="Bộ lọc tìm kiếm">
      <div class="filter-row">
        <div class="search-wrap">
          <svg class="search-icon" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg>
          <input id="searchInput" class="search-input" type="search" placeholder="Tìm theo tên app, nỗi đau, từ khóa ASO, công nghệ (vd: PDF, offline, AdMob, chấm công)..." />
        </div>

        <select id="marketFilter" class="select-control" aria-label="Lọc theo thị trường">
          <option value="all">Mọi thị trường (US + VN)</option>
          <option value="vn">Thị trường Việt Nam</option>
          <option value="global">Quốc tế (Global / US)</option>
        </select>

        <select id="botFilter" class="select-control" aria-label="Lọc theo nguồn bot">
          <option value="all">Tất cả 4 Bot</option>
          <option value="store_clone_bot">Bot 1: App Store / Play Reviews</option>
          <option value="pain_hunter_bot">Bot 2: Reddit &amp; Hacker News</option>
          <option value="launch_wrapper_bot">Bot 3: Product Hunt &amp; GitHub</option>
          <option value="demand_radar_bot">Bot 4: Google Search &amp; Trends</option>
        </select>

        <select id="sortSelect" class="select-control" aria-label="Sắp xếp">
          <option value="score_total">Điểm tổng cao nhất</option>
          <option value="score_money">Tiềm năng kiếm tiền</option>
          <option value="score_mvp">Làm MVP nhanh nhất</option>
          <option value="score_clone">Chiến lược Clone rõ nhất</option>
          <option value="updated_at">Mới cập nhật</option>
        </select>
      </div>

      <div class="pill-row" id="platformPills">
        <button class="filter-pill active" data-platform="all">Tất cả nền tảng</button>
        <button class="filter-pill" data-platform="Android App">Android App</button>
        <button class="filter-pill" data-platform="iOS -> Android Port">iOS → Android Port</button>
        <button class="filter-pill" data-platform="Android + Web">Android + Web</button>
        <button class="filter-pill" data-platform="WebApp / PWA">WebApp / PWA</button>
        <span id="resultCount" class="result-meta tabular">0 kết quả</span>
      </div>
    </section>

    <!-- Ideas Container -->
    <section id="ideasSection">
      <div id="ideasGrid" class="ideas-grid"></div>
    </section>

    <!-- Raw Signals Container -->
    <section id="signalsSection" class="hidden">
      <div id="signalsList" class="signals-list"></div>
    </section>
  </main>

  <!-- Slide-over Blueprint Drawer -->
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
      const STORAGE_KEY = 'idearadar_user_state_v1';

      function loadUserState() {
        try {
          return JSON.parse(localStorage.getItem(STORAGE_KEY) || '{}');
        } catch (e) {
          return {};
        }
      }

      function saveUserState(state) {
        try {
          localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
        } catch (e) {}
      }

      let userState = loadUserState();
      let currentTab = 'ideas';
      let selectedPlatform = 'all';

      const $ = (id) => document.getElementById(id);

      function esc(str) {
        return String(str || '')
          .replace(/&/g, '&amp;')
          .replace(/</g, '&lt;')
          .replace(/>/g, '&gt;')
          .replace(/"/g, '&quot;');
      }

      function getIdeaMeta(id) {
        return userState[id] || { saved: false, status: 'new', note: '' };
      }

      function setIdeaMeta(id, patch) {
        userState[id] = Object.assign(getIdeaMeta(id), patch);
        saveUserState(userState);
        updateCounts();
      }

      function platformBadgeClass(platform) {
        const p = (platform || '').toLowerCase();
        if (p.includes('port')) return 'badge-port';
        if (p.includes('android + web')) return 'badge-hybrid';
        if (p.includes('android')) return 'badge-android';
        return 'badge-web';
      }

      function scoreChipClass(score) {
        if (score >= 82) return 'score-high';
        if (score >= 72) return 'score-mid';
        return 'score-low';
      }

      function botLabel(bot) {
        const map = {
          store_clone_bot: 'Store & Reviews',
          pain_hunter_bot: 'Reddit & HN',
          launch_wrapper_bot: 'PH & GitHub',
          demand_radar_bot: 'Search & Trends',
        };
        return map[bot] || bot;
      }

      function updateCounts() {
        const stats = DATA.stats || {};
        $('updatedAt').textContent = 'Cập nhật: ' + (DATA.generated_at || 'N/A');
        $('kpiTotal').textContent = stats.total_ideas ?? DATA.ideas.length;
        $('kpiAndroid').textContent = stats.android_ideas ?? 0;
        $('kpiPorts').textContent = stats.ios_ports ?? 0;
        $('kpiWeb').textContent = stats.web_ideas ?? 0;
        $('kpiTopScore').textContent = (stats.top_score ?? 0) + '/100';
        $('kpiSignalsSub').textContent = (stats.total_signals ?? DATA.signals.length) + ' tín hiệu thô';

        const savedCount = DATA.ideas.filter((i) => getIdeaMeta(i.id).saved).length;
        $('tabIdeasCount').textContent = DATA.ideas.length;
        $('tabSavedCount').textContent = savedCount;
        $('tabSignalsCount').textContent = DATA.signals.length;
      }

      function filterIdeas() {
        const q = $('searchInput').value.trim().toLowerCase();
        const market = $('marketFilter').value;
        const bot = $('botFilter').value;
        const sortBy = $('sortSelect').value;

        let list = DATA.ideas.slice();
        if (currentTab === 'saved') {
          list = list.filter((i) => getIdeaMeta(i.id).saved);
        }
        if (selectedPlatform !== 'all') {
          list = list.filter((i) => i.platform === selectedPlatform);
        }
        if (market === 'vn') {
          list = list.filter((i) => (i.market || '').toLowerCase().includes('việt') || (i.market || '').toLowerCase().includes('vn'));
        } else if (market === 'global') {
          list = list.filter((i) => (i.market || '').toLowerCase().includes('global') || (i.market || '').toLowerCase().includes('us'));
        }
        if (bot !== 'all') {
          list = list.filter((i) => i.source_bot === bot);
        }
        if (q) {
          list = list.filter((i) => {
            const hay = [
              i.title, i.tagline, i.pain_summary, i.clone_strategy,
              i.monetization_model, i.tech_stack, i.source_name,
              (i.aso_seo_keywords || []).join(' '),
              (i.mvp_features || []).join(' '),
            ].join(' ').toLowerCase();
            return hay.includes(q);
          });
        }

        list.sort((a, b) => {
          if (sortBy === 'updated_at') return String(b.updated_at).localeCompare(String(a.updated_at));
          return (Number(b[sortBy]) || 0) - (Number(a[sortBy]) || 0);
        });
        return list;
      }

      function renderAxis(label, val) {
        const pct = Math.min(100, Math.max(0, (Number(val || 0) / 20) * 100));
        const high = Number(val || 0) >= 16 ? ' high' : '';
        return `
          <div class="axis-item">
            <div class="axis-head"><span>${label}</span><strong class="tabular">${val}</strong></div>
            <div class="axis-track"><div class="axis-fill${high}" style="width:${pct}%"></div></div>
          </div>
        `;
      }

      function renderIdeas() {
        const list = filterIdeas();
        $('resultCount').textContent = `${list.length} ý tưởng`;
        const grid = $('ideasGrid');

        if (!list.length) {
          grid.innerHTML = `<div class="empty-state" style="grid-column:1/-1;">Không có ý tưởng nào khớp bộ lọc hiện tại. Hãy thử đổi bộ lọc hoặc chạy lại bot để thu thập thêm tín hiệu mới.</div>`;
          return;
        }

        grid.innerHTML = list.map((idea) => {
          const meta = getIdeaMeta(idea.id);
          const starFill = meta.saved ? 'currentColor' : 'none';
          return `
            <article class="idea-card" data-id="${esc(idea.id)}">
              <div class="card-top">
                <div class="badges">
                  <span class="badge ${platformBadgeClass(idea.platform)}">${esc(idea.platform)}</span>
                  <span class="badge badge-neutral">${esc(idea.market)}</span>
                  <span class="badge ${idea.opportunity_type === 'Clone & Fix' ? 'badge-rose' : 'badge-neutral'}">${esc(idea.opportunity_type)}</span>
                </div>
                <div class="score-group">
                  <span class="score-chip tabular ${scoreChipClass(idea.score_total)}" title="Tổng điểm 5 tiêu chí">${idea.score_total}<small>/100</small></span>
                  <button class="icon-btn ${meta.saved ? 'saved' : ''}" data-action="save" data-id="${esc(idea.id)}" aria-label="Lưu ý tưởng" title="Lưu vào Shortlist">
                    <svg width="16" height="16" viewBox="0 0 24 24" fill="${starFill}" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/></svg>
                  </button>
                </div>
              </div>

              <div>
                <h3 class="card-title" data-action="open" data-id="${esc(idea.id)}">${esc(idea.title)}</h3>
                <p class="card-tagline">${esc(idea.tagline)}</p>
              </div>

              <div class="axes-strip" aria-label="Điểm chi tiết 5 trục (thang 20)">
                ${renderAxis('Đau', idea.score_pain)}
                ${renderAxis('Tiền', idea.score_money)}
                ${renderAxis('MVP', idea.score_mvp)}
                ${renderAxis('Khe', idea.score_competition)}
                ${renderAxis('Clone', idea.score_clone)}
              </div>

              <p class="card-pain">${esc(idea.pain_summary)}</p>

              <div class="card-meta-line">
                <div class="meta-row">
                  <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M16 8h-6a2 2 0 1 0 0 4h4a2 2 0 1 1 0 4H8"/><path d="M12 18V6"/></svg>
                  <div><strong>Kiếm tiền:</strong> ${esc(idea.monetization_model)}</div>
                </div>
                <div class="meta-row">
                  <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><polyline points="16 18 22 12 16 6"/><polyline points="8 6 2 12 8 18"/></svg>
                  <div><strong>Stack:</strong> ${esc(idea.tech_stack)}</div>
                </div>
              </div>

              <div class="card-footer">
                <select class="status-select" data-action="status" data-id="${esc(idea.id)}" aria-label="Trạng thái theo dõi">
                  <option value="new" ${meta.status === 'new' ? 'selected' : ''}>Trạng thái: Mới</option>
                  <option value="researching" ${meta.status === 'researching' ? 'selected' : ''}>Đang nghiên cứu</option>
                  <option value="building" ${meta.status === 'building' ? 'selected' : ''}>Chốt làm MVP</option>
                  <option value="skip" ${meta.status === 'skip' ? 'selected' : ''}>Bỏ qua</option>
                </select>

                <div class="footer-actions">
                  ${idea.source_url ? `
                    <a class="btn" href="${esc(idea.source_url)}" target="_blank" rel="noopener noreferrer" title="Mở nguồn gốc (${esc(idea.source_name)})">
                      <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg>
                      Nguồn
                    </a>` : ''}
                  <button class="btn btn-primary" data-action="open" data-id="${esc(idea.id)}">
                    Xem Blueprint
                  </button>
                </div>
              </div>
            </article>
          `;
        }).join('');
      }

      function renderSignals() {
        const q = $('searchInput').value.trim().toLowerCase();
        const market = $('marketFilter').value;
        const bot = $('botFilter').value;

        let list = DATA.signals.slice();
        if (market === 'vn') list = list.filter((s) => (s.market || '').toUpperCase() === 'VN');
        if (market === 'global') list = list.filter((s) => (s.market || '').toUpperCase() === 'US');
        if (bot !== 'all') list = list.filter((s) => s.source_bot === bot);
        if (q) {
          list = list.filter((s) => (s.title + ' ' + s.summary + ' ' + s.source_name).toLowerCase().includes(q));
        }

        $('resultCount').textContent = `${list.length} tín hiệu thô`;
        const box = $('signalsList');
        if (!list.length) {
          box.innerHTML = `<div class="empty-state">Không có tín hiệu thô nào khớp bộ lọc.</div>`;
          return;
        }

        box.innerHTML = list.map((s) => `
          <div class="signal-row">
            <div class="signal-head">
              <div class="badges">
                <span class="badge ${platformBadgeClass(s.platform_hint)}">${esc(s.platform_hint)}</span>
                <span class="badge badge-neutral">${esc(s.source_name)}</span>
                <span class="badge badge-neutral">${esc(s.market)}</span>
                <span class="badge badge-neutral">${esc(botLabel(s.source_bot))}</span>
              </div>
              <span class="badge badge-neutral tabular">Signal: ${Math.round(s.engagement_score || 0)}</span>
            </div>
            <a class="signal-title" href="${esc(s.url || '#')}" target="_blank" rel="noopener noreferrer">${esc(s.title)}</a>
            <p class="signal-summary">${esc(s.summary)}</p>
          </div>
        `).join('');
      }

      function openDrawer(ideaId) {
        const idea = DATA.ideas.find((i) => i.id === ideaId);
        if (!idea) return;
        const meta = getIdeaMeta(idea.id);

        $('drawerBadges').innerHTML = `
          <span class="badge ${platformBadgeClass(idea.platform)}">${esc(idea.platform)}</span>
          <span class="badge badge-neutral">${esc(idea.market)}</span>
          <span class="badge badge-neutral">${esc(idea.opportunity_type)}</span>
          <span class="score-chip tabular ${scoreChipClass(idea.score_total)}" style="padding:2px 8px;font-size:13px;">${idea.score_total}/100</span>
        `;
        $('drawerTitle').textContent = idea.title;
        $('drawerTagline').textContent = idea.tagline;

        const quotesHtml = (idea.customer_quotes || []).length
          ? `<ul class="quote-list">${idea.customer_quotes.map((q) => `<li>"${esc(q)}"</li>`).join('')}</ul>`
          : '';

        const mvpHtml = (idea.mvp_features || []).length
          ? `<ol class="mvp-list">${idea.mvp_features.map((f) => `<li>${esc(f)}</li>`).join('')}</ol>`
          : '<p>Chưa có danh sách MVP.</p>';

        const kwHtml = (idea.aso_seo_keywords || []).length
          ? `<div class="kw-wrap">${idea.aso_seo_keywords.map((k) => `<span class="kw-chip">${esc(k)}</span>`).join('')}</div>`
          : '<p>Chưa có từ khóa.</p>';

        $('drawerBody').innerHTML = `
          <div class="axes-strip">
            ${renderAxis('Đau', idea.score_pain)}
            ${renderAxis('Tiền', idea.score_money)}
            ${renderAxis('MVP', idea.score_mvp)}
            ${renderAxis('Khe', idea.score_competition)}
            ${renderAxis('Clone', idea.score_clone)}
          </div>

          <div class="detail-section">
            <h4>Nỗi đau thực tế &amp; Bằng chứng khách hàng</h4>
            <p>${esc(idea.pain_summary)}</p>
            ${quotesHtml}
          </div>

          <div class="detail-section">
            <h4>Chiến lược Clone &amp; Cải tiến (USP)</h4>
            <p>${esc(idea.clone_strategy)}</p>
          </div>

          <div class="detail-section">
            <h4>Tính năng MVP hoàn thiện trong 7–14 ngày</h4>
            ${mvpHtml}
          </div>

          <div class="detail-section">
            <h4>Mô hình kiếm tiền &amp; Tech Stack</h4>
            <p style="margin-bottom:8px;"><strong>Kiếm tiền:</strong> ${esc(idea.monetization_model)}</p>
            <p><strong>Tech Stack:</strong> ${esc(idea.tech_stack)}</p>
          </div>

          <div class="detail-section">
            <h4>Từ khóa ASO (Google Play) / SEO</h4>
            ${kwHtml}
          </div>

          <div class="detail-section">
            <h4>Rủi ro &amp; Cách né</h4>
            <p>${esc(idea.risks || 'Kiểm tra kỹ chính sách Google Play & bản quyền thương hiệu trước khi đặt tên app.')}</p>
          </div>

          <div class="detail-section">
            <h4>Ghi chú cá nhân (Lưu tự động trên trình duyệt)</h4>
            <textarea id="drawerNote" class="notes-area" placeholder="Viết thêm ý tưởng tính năng, kế hoạch đặt tên package, đối thủ cần soi thêm...">${esc(meta.note || '')}</textarea>
          </div>

          <div style="display:flex; gap:10px; flex-wrap:wrap;">
            ${idea.source_url ? `
              <a class="btn btn-primary" href="${esc(idea.source_url)}" target="_blank" rel="noopener noreferrer">
                Mở nguồn gốc (${esc(idea.source_name)})
              </a>` : ''}
            <button id="drawerSaveBtn" class="btn">
              ${meta.saved ? 'Bỏ khỏi Shortlist' : 'Lưu vào Shortlist'}
            </button>
          </div>
        `;

        $('drawerNote').addEventListener('input', (e) => {
          setIdeaMeta(idea.id, { note: e.target.value });
        });

        $('drawerSaveBtn').addEventListener('click', () => {
          const cur = getIdeaMeta(idea.id).saved;
          setIdeaMeta(idea.id, { saved: !cur });
          $('drawerSaveBtn').textContent = !cur ? 'Bỏ khỏi Shortlist' : 'Lưu vào Shortlist';
          render();
        });

        $('drawerBackdrop').classList.add('open');
      }

      function closeDrawer() {
        $('drawerBackdrop').classList.remove('open');
      }

      function render() {
        updateCounts();
        const isSignals = currentTab === 'signals';
        $('ideasSection').classList.toggle('hidden', isSignals);
        $('signalsSection').classList.toggle('hidden', !isSignals);
        $('platformPills').querySelectorAll('.filter-pill').forEach((btn) => {
          btn.style.display = isSignals ? 'none' : '';
        });

        if (isSignals) renderSignals();
        else renderIdeas();
      }

      // Tab events
      document.querySelectorAll('.seg-btn').forEach((btn) => {
        btn.addEventListener('click', () => {
          document.querySelectorAll('.seg-btn').forEach((b) => {
            b.classList.remove('active');
            b.setAttribute('aria-selected', 'false');
          });
          btn.classList.add('active');
          btn.setAttribute('aria-selected', 'true');
          currentTab = btn.dataset.tab;
          render();
        });
      });

      // Platform pills
      $('platformPills').addEventListener('click', (e) => {
        const pill = e.target.closest('.filter-pill');
        if (!pill) return;
        $('platformPills').querySelectorAll('.filter-pill').forEach((p) => p.classList.remove('active'));
        pill.classList.add('active');
        selectedPlatform = pill.dataset.platform;
        render();
      });

      // Search & dropdowns
      ['searchInput', 'marketFilter', 'botFilter', 'sortSelect'].forEach((id) => {
        $(id).addEventListener('input', render);
        $(id).addEventListener('change', render);
      });

      // Card actions delegation
      $('ideasGrid').addEventListener('click', (e) => {
        const saveBtn = e.target.closest('[data-action="save"]');
        if (saveBtn) {
          const id = saveBtn.dataset.id;
          setIdeaMeta(id, { saved: !getIdeaMeta(id).saved });
          render();
          return;
        }
        const openEl = e.target.closest('[data-action="open"]');
        if (openEl) {
          openDrawer(openEl.dataset.id);
        }
      });

      $('ideasGrid').addEventListener('change', (e) => {
        const sel = e.target.closest('[data-action="status"]');
        if (sel) {
          setIdeaMeta(sel.dataset.id, { status: sel.value });
        }
      });

      // Drawer close
      $('drawerClose').addEventListener('click', closeDrawer);
      $('drawerBackdrop').addEventListener('click', (e) => {
        if (e.target === $('drawerBackdrop')) closeDrawer();
      });
      document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape') closeDrawer();
      });

      // Export Shortlist Markdown
      $('exportBtn').addEventListener('click', () => {
        const saved = DATA.ideas.filter((i) => getIdeaMeta(i.id).saved);
        const target = saved.length ? saved : DATA.ideas.slice(0, 10);
        const lines = [
          `# Shortlist Ý Tưởng App Android & WebApp (${DATA.generated_at})`,
          '',
          ...target.map((i, idx) => {
            const m = getIdeaMeta(i.id);
            return [
              `## ${idx + 1}. ${i.title} (${i.score_total}/100 — ${i.platform})`,
              `- **Thị trường:** ${i.market} | **Cơ hội:** ${i.opportunity_type}`,
              `- **Nỗi đau:** ${i.pain_summary}`,
              `- **Chiến lược Clone & Fix:** ${i.clone_strategy}`,
              `- **MVP:** ${(i.mvp_features || []).join(' · ')}`,
              `- **Kiếm tiền:** ${i.monetization_model}`,
              `- **Stack:** ${i.tech_stack}`,
              i.source_url ? `- **Nguồn:** ${i.source_url}` : '',
              m.note ? `- **Ghi chú của tôi:** ${m.note}` : '',
              '',
            ].filter(Boolean).join('\n');
          }),
        ].join('\n');

        const blob = new Blob([lines], { type: 'text/markdown;charset=utf-8' });
        const a = document.createElement('a');
        a.href = URL.createObjectURL(blob);
        a.download = `idea-shortlist-${new Date().toISOString().slice(0, 10)}.md`;
        a.click();
        URL.revokeObjectURL(a.href);
      });

      render();
    })();
  </script>
</body>
</html>
"""
