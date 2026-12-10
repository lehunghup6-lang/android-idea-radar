# IdeaRadar v2 — Săn Ý Tưởng Đại Dương Xanh (Android & WebApp)

Hệ thống **5 con Bot tự động (Blue Ocean Edition)** chuyên săn ý tưởng **App Android (ưu tiên)** & **WebApp / PWA** **ÍT ĐỐI THỦ / CHƯA CÓ APP / APP CŨ BỊ BỎ HOANG** cho cả thị trường **Quốc tế (US/Global)** lẫn **Việt Nam (VN)** — tích hợp **kiểm chứng độ bão hòa trực tiếp trên Google Play Store** cho từng ý tưởng.

---

## Điểm khác biệt của v2 (Chống Đại Dương Đỏ)

1. **Tự động loại bỏ đại dương đỏ:** Không lãng phí thời gian vào các ngách bão hòa (`PDF scanner`, `sổ thu chi thường`, `ghi âm thường`, `to-do list`...). Nếu Top Google Play đã có ≥ 2 app khỏe mạnh `≥ 5M` lượt tải, bot tự loại hoặc phạt mạnh điểm cạnh tranh.
2. **Săn App Bị Bỏ Rơi (`Abandoned Goldmine`):** Kiểm tra trực tiếp `lastUpdatedOn` & `realInstalls` trên Play Store — săn các app từng đạt `10K–2M` tải nhưng **> 15 tháng dev không cập nhật** (đang lỗi trên Android 14/15/16).
3. **Lọc gắt `iOS-Only Port`:** Quét sâu Top 65 iOS Paid/Free (US + VN) và **chỉ giữ lại app 100% vắng bóng trên Google Play** (hoặc bản Android `< 3.85★` / bỏ hoang).
4. **Đào nhu cầu *"Chưa có app"* & Automation Hacks:** Quét `r/SomebodyMakeThis`, `r/AppIdeas`, `r/androidapps` (chỉ lấy bài `[Request]`, loại bỏ bài tự quảng cáo), **`r/tasker`**, **`r/AutomateUser`**, **`r/shortcuts`** (những việc người dùng phải tự chế macro phức tạp vì chưa ai đóng gói thành app 1-chạm).
5. **Kiểm chứng Google Play trực tiếp sau khi AI chấm điểm:** Mỗi ý tưởng Android được bot tự tra từ khóa ASO chính trên Play Store và gắn nhãn minh bạch (*Đại dương xanh · Đối thủ bỏ hoang · Ngách mở · Bão hòa*) kèm Top 3 đối thủ thực tế (lượt tải, rating, ngày cập nhật cuối).

---

## Kiến Trúc 5 Con Bot

| Bot | File | Nhiệm vụ chính |
|---|---|---|
| **Bot 1 — StoreCloneBot v2** | `bots/store_clone_bot.py` | Săn **iOS-Only Exclusives (US + VN)**, **App Play Store bỏ hoang (>15 tháng)** & **Ngách nghề siêu hẹp** (vật liệu xây dựng, phòng trọ, hồ cá, mộc, tiệm nail/tóc, đọc tiền CK ngân hàng, chụp ảnh thẻ, thú cưng, cây cảnh...). |
| **Bot 2 — PainHunterBot v2** | `bots/pain_hunter_bot.py` | Săn bài kêu gọi tạo app (`r/somebodymakethis`, `r/appideas`, strict `[Request]` trên `r/androidapps`), **Automation Workarounds (`r/tasker`, `r/automateuser`, `r/shortcuts`)** & **Hacker News (`Ask HN` / `Show HN`)**. |
| **Bot 3 — LaunchWrapperBot v2** | `bots/launch_wrapper_bot.py` | Săn tool **GitHub mới tạo 30 ngày** (CLI/Python/Rust/AI local/Self-hosted **chưa có app Android**) & **Product Hunt** (tool Web/iOS/Mac chưa có bản Android). |
| **Bot 4 — DemandRadarBot v2** | `bots/demand_radar_bot.py` | Quét **Google Autocomplete** theo cụm tìm kiếm *"có app nào giúp..."*, *"is there an app that..."*, *"app dành cho..."* (US + VN) & **Google Trends Tech/Utility**. |
| **Bot 5 — IdeaAnalystBot v2** | `analyst.py` | **Gemini Free Tier** lọc rác, cấm đại dương đỏ, chấm 5 trục (/100) + **Live Play Store Competition Verifier** → xuất **Web Dashboard** (`docs/index.html`) và **Báo cáo Markdown** (`reports/LATEST.md`). |

---

## Chạy Cục Bộ & Tự Động Trên GitHub

```powershell
# Chạy cục bộ 1 lệnh
python run_all.py

# Quét sâu hơn (nhiều ngách hơn)
python run_all.py --full

# Chạy xong gửi Top ý tưởng qua Telegram
python run_all.py --telegram
```

- **Web Dashboard online (tự cập nhật 07:00 sáng mỗi ngày):** https://lehunghup6-lang.github.io/android-idea-radar/
- **Lịch chạy GitHub Actions:** `.github/workflows/daily_hunt.yml` (`0 0 * * *` UTC = 07:00 sáng giờ VN).
