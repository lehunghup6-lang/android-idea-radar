# IdeaRadar v4 — Soi Tường Top 6 CH Play + Chrome Extension & WebApp SEO

Hệ thống **6 con Bot tự động (Wall-Killer Edition)** chuyên săn ý tưởng **Android Tường Yếu**, **Chrome Extension** và **WebApp công cụ SEO / Micro-SaaS** cho cả thị trường **Quốc tế (US/Global)** lẫn **Việt Nam (VN)**.

---

## Cơ chế chống "Ảo tưởng cạnh tranh" của v4

1. **Soi thẳng Tường Top 6 của từ khóa gốc ngắn (2–3 từ):**
   - Không còn tự lừa mình bằng từ khóa dài 5 từ — bot gõ thẳng từ khóa ngắn người dùng hay tìm trên CH Play (vd: `dịch màn hình`, `phạt nguội`, `tính lương`, `screen translator`, `obd2 scanner`) rồi chấm **6 kết quả đầu tiên trên màn hình**.
   - Hễ có **`≥ 3/6` app đạt `≥ 4.5★` và `≥ 50K` tải** (như `ảnh thẻ` `4/6`, `ôn thi gplx` `4/6`) → **GẠCH THẲNG (`Tường đặc`)**!
   - Chỉ giữ lại các ngách **tổng cầu Top 6 lớn (`≥ 180K` VN / `≥ 300K` US)** NHƯNG **Tường Top 6 yếu (`0/6`, `1/6`, tối đa `2/6` app `≥ 4.5★`)**.
2. **Mở rộng sang 2 kênh không bị 6 studio 4.8★ dựng tường:**
   - **Bot 5 (`bots/web_ext_bot.py`) — Chrome Web Store Miner:** Cào trực tiếp kết quả tìm kiếm Chrome Web Store (Shopee, TikTok Shop, Facebook, YouTube, Sheets, ChatGPT, LinkedIn...) để săn ngách có lượng đánh giá thật nhưng Top 6 chỉ có 0–2 extension mạnh (làm 3–7 ngày, cực dễ lên Top).
   - **WebApp SEO / Tool Online:** Săn cụm tìm kiếm `web tính ...`, `công cụ online ...`, `tra cứu ...`, `free online calculator/tool` nơi người dùng **không muốn cài app**.

---

## Chạy Cục Bộ & Tự Động Hằng Ngày

```powershell
# Chạy toàn bộ 5 bot thu thập + Gemini AI + Wall-Killer Top 6
python run_all.py

# Quét sâu mở rộng
python run_all.py --full
```

- **Web Dashboard online (tự cập nhật 07:00 sáng hằng ngày):** https://lehunghup6-lang.github.io/android-idea-radar/
- **Lịch chạy GitHub Actions:** `.github/workflows/daily_hunt.yml` (`0 0 * * *` UTC = 07:00 sáng giờ VN).
