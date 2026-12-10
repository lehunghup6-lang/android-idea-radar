# IdeaRadar — Hệ Thống 5 Con Bot Săn Ý Tưởng App Android & WebApp Tự Động

Hệ thống tự động hóa 100% miễn phí giúp săn ý tưởng **App Android (ưu tiên: AdMob / IAP / Offline Utility / Port từ iOS)** kết hợp **WebApp / PWA / Micro-SaaS** cho cả thị trường **Quốc tế (US/Global)** và **Việt Nam (VN)** — chạy cục bộ 1 lệnh hoặc tự động hằng ngày lúc **07:00 sáng (ICT)** trên **GitHub Actions** kèm Dashboard duyệt ý tưởng trực tiếp trên **GitHub Pages**.

---

## Kiến Trúc 5 Con Bot

| Bot | File | Nhiệm vụ & Nguồn dữ liệu |
|---|---|---|
| **Bot 1: StoreCloneBot** | `bots/store_clone_bot.py` | Quét **Apple App Store Top Paid & Top Free (US + VN)** rồi đối chiếu sang Google Play để phát hiện **kèo Port iOS → Android**; đồng thời cào **review 1★–2★ trên Google Play** ở các ngách tiện ích để tìm lỗi bị khách chửi nhiều nhất (Clone & Fix); quét **F-Droid** tìm app offline mã nguồn mở. |
| **Bot 2: PainHunterBot** | `bots/pain_hunter_bot.py` | Đào nỗi đau thật & bài xin app trên **Reddit** (`r/androidapps`, `r/somebodymakethis`, `r/appideas`, `r/sideproject`, `r/microsaas`, `r/saas`, `r/selfhosted`, `r/productivity` qua Arctic Shift + Pullpush fallback) và **Hacker News** (`Ask HN` / `Show HN`). |
| **Bot 3: LaunchWrapperBot** | `bots/launch_wrapper_bot.py` | Săn sản phẩm vừa launch trên **Product Hunt**, các repo tăng sao nhanh trên **GitHub** (tìm tool CLI/open-source để bọc thành App Android / WebApp 1-chạm), và **Dev.to** (`#android`, `#showdev`). |
| **Bot 4: DemandRadarBot** | `bots/demand_radar_bot.py` | Quét ma trận **Google Autocomplete (US + VN)** để bắt cụm từ khóa nhu cầu tìm kiếm thật (phục vụ ASO/SEO) và **Google Trends Daily RSS (US + VN)**. |
| **Bot 5: IdeaAnalystBot** | `analyst.py` | Dùng **Gemini API (Free Tier)** lọc rác, khử trùng lặp qua SQLite (`data/ideas.db`), chấm điểm **5 trục (/100)**: *Nỗi đau · Kiếm tiền · MVP 7–14 ngày · Khe cạnh tranh · Chiến lược Clone*, và xuất Blueprint chi tiết ra **Web Dashboard** (`docs/index.html`) + **Báo cáo Markdown** (`reports/LATEST.md`). |

---

## Chạy Cục Bộ (Local)

```powershell
# Cài thư viện (chỉ cần chạy lần đầu)
pip install -r requirements.txt

# Chạy toàn bộ 4 bot + phân tích Gemini AI + dựng Dashboard
python run_all.py

# Quét sâu hơn (nhiều ngách Play Store & App Store hơn)
python run_all.py --full

# Chạy riêng 1 vài bot cụ thể
python run_all.py --bots store,pain

# Chạy kèm gửi tóm tắt Top ý tưởng vào Telegram Saved Messages (máy cá nhân)
python run_all.py --telegram
```

Mở xem kết quả ngay:
- **Web Dashboard tương tác:** mở trực tiếp `docs/index.html` trên trình duyệt (lọc theo Android / iOS Port / WebApp, tìm kiếm, lưu Shortlist, ghi chú, xuất Markdown).
- **Báo cáo Markdown mới nhất:** `reports/LATEST.md`.

---

## Vận Hành Tự Động Hằng Ngày Trên GitHub Actions

Workflow đã cấu hình sẵn trong `.github/workflows/daily_hunt.yml` (chạy tự động mỗi ngày lúc **00:00 UTC = 07:00 sáng giờ VN** và hỗ trợ bấm tay `Run workflow`).

1. **Secrets cần có trên GitHub Repo** (`Settings -> Secrets and variables -> Actions`):
   - `GEMINI_API_KEY` *(bắt buộc để Bot 5 chấm điểm & viết Blueprint)*
   - `TELEGRAM_BOT_TOKEN` và `TELEGRAM_CHAT_ID` *(tùy chọn — nếu muốn bot tự gửi tin nhắn Top ý tưởng qua Telegram mỗi sáng)*
2. **Bật GitHub Pages** (`Settings -> Pages`):
   - Source: **Deploy from a branch** → Branch **`main`**, Folder **`/docs`**.
   - Mỗi sáng bot tự quét, commit `data/ideas.db`, `reports/` và cập nhật trang Web Dashboard công khai/riêng tư của bạn.

---

## Tùy Biến Ngách Săn Ý Tưởng

Chỉnh trực tiếp trong `config.py`:
- `PLAY_STORE_NICHES`: thêm/bớt ngách tìm kiếm & bóc review 1–2★ (cả US lẫn VN).
- `REDDIT_SUBREDDITS`: thêm subreddit ngách chuyên sâu (vd: `r/fitness`, `r/freelance`, `r/Notion`, `r/Excel`).
- `AUTOCOMPLETE_SEEDS`: thêm cụm từ khóa gốc để bot mở rộng gợi ý tìm kiếm mỗi ngày.
