# IdeaRadar v3 — Săn Kèo Vùng Vàng (Đông Khách Thật · Vào Được)

Hệ thống **5 con Bot tự động (Goldilocks "Vùng Vàng" Edition)** săn ý tưởng **App Android (ưu tiên)** & **WebApp / PWA** cho cả thị trường **Quốc tế (US/Global)** lẫn **Việt Nam (VN)** — loại bỏ **cả 2 thái cực**:
- ❌ **Sa mạc ít người xài (Ghost Town):** Tổng lượt tải Top 3 Google Play `< 180K` hoặc app iOS chỉ có vài chục đánh giá ảo.
- ❌ **Đại dương đỏ bão hòa (Red Ocean):** Ngách bị ≥ 2 ông lớn `≥ 25M` tải (`≥ 4.4★`) khóa chặt mà không có app trẻ nào bứt phá.

---

## 3 Mỏ Vàng Vùng Vàng (Cầu Đã Lớn, Cung Đang Hở)

1. **App Trẻ Bùng Nổ (`Rising Young App` — Chuẩn AppMagic/SensorTower):**
   - Đọc trực tiếp ngày phát hành (`released`) + lượt tải thật (`realInstalls`) trên Google Play (cả US & VN).
   - Săn các app **mới ra mắt 2025–2026** nhưng đã cán mốc **`80K – 15M` lượt tải thật** → Chứng minh cùng lúc: **cực đông người xài** VÀ **người mới vẫn lên Top dễ dàng**.
2. **iOS Đông Khách Thật → Android (`iOS Proven Demand`):**
   - Dùng **Apple iTunes Lookup API** kiểm tra **`userRatingCount` thật** (loại bỏ hoàn toàn các app top Paid ảo chỉ có 3–30 đánh giá).
   - Chỉ giữ app có **`≥ 500` đánh giá thật** (hoặc app mới `< 6` tháng tăng tốc `≥ 100` ratings) mà Google Play chưa có hoặc bản Android `< 3.95★`.
3. **Đông Khách Nhưng Đối Thủ Yếu / Bỏ Hoang (`200K – 20M` tải):**
   - Tổng cầu Top 3 `≥ 180K` lượt tải thật, nhưng đối thủ đang bị `< 4.1★` (quảng cáo bẩn, paywall cắt cổ, lag) hoặc bỏ cập nhật `> 12` tháng.
   - Kèm **Bot 2 (`Reddit [Request]/Tasker/HN`)**, **Bot 3 (`GitHub >100★/Product Hunt`)**, **Bot 4 (`Google Search/Trends`)** và **Bot 5 (`Gemini AI + Dual Live Play Store Verifier`)**.

---

## Chạy Cục Bộ & Tự Động Hằng Ngày

```powershell
# Chạy toàn bộ 5 bot + kiểm chứng Play Store + dựng Dashboard
python run_all.py

# Quét sâu mở rộng
python run_all.py --full

# Chạy kèm gửi Top ý tưởng qua Telegram
python run_all.py --telegram
```

- **Web Dashboard online (tự cập nhật 07:00 sáng hằng ngày):** https://lehunghup6-lang.github.io/android-idea-radar/
- **Lịch chạy GitHub Actions:** `.github/workflows/daily_hunt.yml` (`0 0 * * *` UTC = 07:00 sáng giờ VN).
