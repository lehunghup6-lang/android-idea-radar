window.__IDEA_RADAR_DATA__ = {
  "generated_at": "2026-12-10 04:48 UTC",
  "stats": {
    "total_ideas": 30,
    "android_ideas": 26,
    "ios_ports": 2,
    "web_ideas": 6,
    "vn_ideas": 13,
    "top_score": 90,
    "total_signals": 89
  },
  "ideas": [
    {
      "id": "d8e1e15755a6561100",
      "title": "Sổ Thu Chi Local — Quản lý Chi tiêu Offline Không Cần Tài Khoản",
      "tagline": "Ghi chép thu chi 1-chạm, theo dõi nợ gối đầu, xuất báo cáo PDF/Excel 100% offline không lo mất dữ liệu",
      "platform": "Android App",
      "opportunity_type": "Clone & Fix",
      "market": "Việt Nam",
      "source_bot": "store_clone_bot",
      "source_name": "Google Play VN Reviews",
      "source_url": "https://play.google.com/store/apps/details?id=com.blodhgard.easybudget",
      "pain_summary": "Nhiều app quản lý chi tiêu Top Play Store bị người dùng Việt chửi gay gắt vì ép đăng ký tài khoản, tự động mất dữ liệu khi chuyển năm mới hoặc đăng nhập lại, vừa vào tạo 3-4 danh mục đã ép mua gói Pro 400k/năm. Ngoài ra, người dùng không thể xuất báo cáo PDF/Excel để in ấn hoặc nộp cho kế toán gia đình.",
      "clone_strategy": "Clone giao diện nhập thu chi siêu nhanh (3 giây/giao dịch), loại bỏ hoàn toàn bắt buộc đăng nhập. Mọi dữ liệu lưu SQLite local + backup Google Drive cá nhân. Mở rộng tính năng theo dõi sổ nợ/cho vay gối đầu (điểm các app đối thủ thiếu) và cho phép xuất PDF/Excel miễn phí.",
      "monetization_model": "AdMob Banner nhẹ cuối màn hình + Interstitial Ad chỉ xuất hiện khi ấn Xuất Báo Cáo. Gói IAP $2.99 / 69k VNĐ mua đứt 1 lần bỏ quảng cáo vĩnh viễn.",
      "tech_stack": "Kotlin + Jetpack Compose + Room DB + MPAndroidChart + Apache POI (xuất Excel/PDF)",
      "risks": "Cạnh tranh từ các app ngân hàng có tính năng phân tích chi tiêu. Né bằng cách nhấn mạnh tính riêng tư tuyệt đối (100% offline, không đồng bộ cloud server thứ 3).",
      "score_total": 90,
      "score_pain": 19,
      "score_money": 17,
      "score_mvp": 19,
      "score_competition": 16,
      "score_clone": 19,
      "created_at": "2026-12-10T04:48:26Z",
      "updated_at": "2026-12-10T04:48:26Z",
      "source_signal_ids": [
        "53fd5db8910bf18a298c"
      ],
      "customer_quotes": [
        "Mới tạo 3 cái, thêm mục thứ 4 là bắt nạp nâng cấp, chưa trải nghiệm đc gì, làm mất hứng",
        "Tôi bỏ 14.000 won để mua bản cao cấp nhưng lại không thể xuất được file báo cáo thu chi ra bản in. Sau khi đăng nhập lại thì mọi dữ liệu đã biến mất",
        "do có chứa quảng cáo toàn màn hình nên dẹp qua 1 bên, còn giá thì quá cao"
      ],
      "mvp_features": [
        "Nhập thu/chi nhanh với gợi ý danh mục thông minh",
        "Sổ quản lý nợ & cho vay (thêm khoản nợ vào hồ sơ có sẵn, nhắc lịch trả nợ)",
        "Xuất báo cáo PDF/Excel theo tháng/năm chuẩn in ấn",
        "Sao lưu & khôi phục 1-chạm qua Google Drive cá nhân (hoặc file JSON local)"
      ],
      "aso_seo_keywords": [
        "quan ly chi tieu offline",
        "so thu chi khong dang nhap",
        "quan ly tai chinh ca nhan excel",
        "so no cho vay offline"
      ]
    },
    {
      "id": "654e7a989e8841f092",
      "title": "RollieCam — Máy Ảnh Film 35mm Retro Vintage",
      "tagline": "Tạo ra những bức ảnh màu film 35mm chân thực ngay khi chụp mà không cần chỉnh sửa hậu kỳ complex",
      "platform": "Android App",
      "opportunity_type": "Clone & Fix",
      "market": "Global + VN",
      "source_bot": "store_clone_bot",
      "source_name": "App Store VN (top-paid)",
      "source_url": "https://apps.apple.com/vn/app/rollies-35mm-film-camera/id6805318319?uo=2",
      "pain_summary": "ROLLIE'S đang đứng #1 Top Paid iOS Việt Nam với giá 59.000đ chứng minh giới trẻ cực kỳ thích chụp ảnh màu film retro 36 kiểu. Các app chụp ảnh film hiện tại trên Google Play hoặc ép xem quảng cáo mỗi lần chụp, hoặc bắt trả tiền đăng ký theo tháng đắt đỏ.",
      "clone_strategy": "Clone cơ chế 'cuộn film 36 tấm' và màu ảnh quang học của ROLLIE'S nhưng tối ưu giao diện camera chụp nhanh trên Android. Cung cấp gói mua đứt theo cuộn film hoặc mua 1 lần sở hữu toàn bộ máy ảnh.",
      "monetization_model": "Miễn phí 1 cuộn film mặc định (xem video ngắn để rửa thêm cuộn); Mua gói VIP $1.99 / 49.000đ mở khóa vĩnh viễn tất cả cuộn film & camera.",
      "tech_stack": "Flutter / Kotlin + CameraX + GPUImage / RenderScript + OpenCV Shader filters",
      "risks": "Cần tối ưu thuật toán xử lý màu/shader filter để chụp không bị giật lag trên máy Android yếu.",
      "score_total": 89,
      "score_pain": 18,
      "score_money": 18,
      "score_mvp": 18,
      "score_competition": 16,
      "score_clone": 19,
      "created_at": "2026-12-10T04:42:18Z",
      "updated_at": "2026-12-10T04:42:18Z",
      "source_signal_ids": [
        "70294cc865fa80b02fdd"
      ],
      "customer_quotes": [
        "A little camera shop in your pocket. Pick a lens, load a roll, 36 shots per roll",
        "best android app for photo editing free",
        "Máy ảnh film 35mm màu đẹp không bị dính watermark"
      ],
      "mvp_features": [
        "Giao diện ống kính ngắm Finder và hiệu ứng lên cò rửa ảnh retro",
        "Bộ 5 cuộn film 35mm kinh điển (Kodak Portra, Fuji Pro, Monochromatic)",
        "Xuất ảnh tự động thêm hiệu ứng xước nhẹ, lọt sáng (light leak) và ngày tháng vintage",
        "Chế độ xem album theo dạng cuộn Film Roll đã rửa"
      ],
      "aso_seo_keywords": [
        "35mm film camera app",
        "retro vintage camera android",
        "kodak film filter app",
        "máy ảnh film vintage"
      ]
    },
    {
      "id": "42f1143e012f66d3f1",
      "title": "ShiftMate — Quản Lý & Đổi Ca Làm Việc Cho Nhân Viên",
      "tagline": "Ứng dụng xếp lịch làm việc, tính lương theo giờ và đổi ca 1-chạm mượt mà dành cho nhân viên ca kíp",
      "platform": "Android App",
      "opportunity_type": "Clone & Fix",
      "market": "Global (US)",
      "source_bot": "store_clone_bot",
      "source_name": "App Store US (top-paid)",
      "source_url": "https://apps.apple.com/us/app/hotschedules/id294934058?uo=2",
      "pain_summary": "HotSchedules là app top $2.99 trên iOS US nhưng bản Android bị người dùng đánh giá thấp tệ hại (3.59★) vì lag, hay giật crash và giao diện cũ kĩ. Nhân viên nhà hàng, khách sạn, ca kíp cực kỳ cần một công cụ xếp lịch ca, tính giờ làm và thông báo nhắc ca làm việc chạy mượt trên Android.",
      "clone_strategy": "Làm bản Android offline-first siêu mượt, khắc phục hoàn toàn sự giật lag của HotSchedules. Cho phép cá nhân tự quản lý ca làm, tính nhẩm lương theo giờ, xuất lịch sang Google Calendar và tạo mã QR/link đổi ca với đồng nghiệp.",
      "monetization_model": "Freemium: Dùng cá nhân miễn phí (có AdMob nhẹ); Mua gói Pro $2.99/tháng hoặc $19.99 mua đứt để mở khóa xuất báo cáo Excel/PDF và đồng bộ nhóm.",
      "tech_stack": "Kotlin + Jetpack Compose + Room DB + WorkManager + Firebase Cloud Messaging",
      "risks": "Cần đảm bảo tính năng Remind/Notification hoạt động chính xác 100% trên các dòng máy Android có cơ chế diệt app ngầm nặng (Xiaomi, Oppo).",
      "score_total": 89,
      "score_pain": 17,
      "score_money": 17,
      "score_mvp": 18,
      "score_competition": 19,
      "score_clone": 18,
      "created_at": "2026-12-10T04:42:18Z",
      "updated_at": "2026-12-10T04:42:18Z",
      "source_signal_ids": [
        "7e3bb4457e9185480684"
      ],
      "customer_quotes": [
        "HotSchedules on Android is buggy and constantly crashes when I try to swap shifts",
        "Team members love it because they can swap, pick-up or release shifts with one click",
        "Need a simple shift worker schedule app"
      ],
      "mvp_features": [
        "Lịch làm việc trực quan theo tuần/tháng với mã màu ca làm",
        "Tự động tính tổng số giờ làm và ước tính thu nhập/tiền tip",
        "Tính năng yêu cầu đổi ca (Shift Swap) và gửi thông báo qua notification",
        "Đồng bộ 1-chạm vào Google Calendar / Device Calendar"
      ],
      "aso_seo_keywords": [
        "shift work calendar android",
        "employee scheduling app",
        "hotschedules alternative",
        "shift planner hourly wage tracker"
      ]
    },
    {
      "id": "3fabc8383da22aed17",
      "title": "ScrollStitch Android — Ghép Ảnh Màn Hình Dài Tự Động Từ Video Quay Màn Hình",
      "tagline": "Tự động trích xuất và ghép hội thoại dài (Claude, ChatGPT, Zalo) sắc nét 1-chạm không cắt thủ công",
      "platform": "Android App",
      "opportunity_type": "iOS Port Gap",
      "market": "Global + VN",
      "source_bot": "pain_hunter_bot",
      "source_name": "Reddit r/saas",
      "source_url": "https://www.reddit.com/r/SaaS/comments/1yh3v4h/im_tired_of_screenshoting_chats/",
      "pain_summary": "Người dùng thường xuyên phải chụp màn hình hàng chục tấm hội thoại dài với AI (Claude/ChatGPT) hoặc tin nhắn Zalo/Telegram để chia sẻ. Việc chụp từng tấm rồi cắt ghép thủ công tốn thời gian và dễ lệch khớp, trong khi tính năng cuộn màn hình mặc định trên nhiều dòng Android hay bị lỗi trôi khung.",
      "clone_strategy": "Mang trải nghiệm mượt mà từ bản iOS sang Android: Cho phép người dùng bật quay màn hình nhanh, cuộn đoạn chat, app tự phân tích các frame trùng lập bằng thuật toán Computer Vision để nối thành 1 tấm ảnh dọc duy nhất, tự xóa thông tin nhạy cảm (blur tên/số điện thoại) chỉ bằng 1 nút bấm.",
      "monetization_model": "Freemium: Tải miễn phí ghép tối đa 5 ảnh/ngày có banner AdMob nhẹ. Gói Pro $2.99 (hoặc 49.000 VNĐ mua đứt 1 lần) mở khóa ghép không giới hạn, xuất ảnh siêu phân giải và blur tự động.",
      "tech_stack": "Kotlin + Jetpack Compose + OpenCV / MediaCodec (xử lý video offline) + Room Database",
      "risks": "Cần tối ưu thuật toán OpenCV trên các dòng máy Android cấu hình yếu để tránh trễ frame khi ghép video độ phân giải cao.",
      "score_total": 88,
      "score_pain": 18,
      "score_money": 16,
      "score_mvp": 19,
      "score_competition": 17,
      "score_clone": 18,
      "created_at": "2026-12-10T04:48:26Z",
      "updated_at": "2026-12-10T04:48:26Z",
      "source_signal_ids": [
        "2bd21e1eb54401f6c63a"
      ],
      "customer_quotes": [
        "I always found taking long screenshots on iPhone more complicated than it should be. Especially when I want to discuss something in Reddit with Claude.",
        "No manually cropping and stitching screenshots. Just scroll, come back, and your long screenshot is ready."
      ],
      "mvp_features": [
        "Trích xuất frame từ video quay màn hình và tự ghép thành ảnh dài (Auto Stitching)",
        "Công cụ làm mờ (Blur/Pixelate) vùng thông tin cá nhân bảo mật",
        "Xuất ảnh chất lượng nguyên bản (PNG/JPEG HD) không chèn watermark",
        "Lưu lịch sử ảnh đã ghép hoàn toàn offline trên máy"
      ],
      "aso_seo_keywords": [
        "long screenshot stitcher",
        "ghép ảnh màn hình dài",
        "chat screenshot merger",
        "tailor screenshot android"
      ]
    },
    {
      "id": "b01d1fb92dd6eeebb3",
      "title": "MacroSnap — Tính Calo Offline & Quét Món Ăn Bằng AI (BYOK)",
      "tagline": "App đếm Calo & Macro hoàn toàn offline, tự động điều chỉnh TDEE, hỗ trợ nhúng API Key cá nhân để AI nhận diện món ăn Việt & Quốc tế",
      "platform": "Android App",
      "opportunity_type": "Wrapper / Tool SEO",
      "market": "Global + VN",
      "source_bot": "launch_wrapper_bot",
      "source_name": "GitHub Trending (WebApp Micro-SaaS/PWA)",
      "source_url": "https://github.com/NathanP278/openCalory",
      "pain_summary": "Các app đếm calo phổ biến như MyFitnessPal hay FatSecret liên tục ép người dùng trả tiền theo tháng ($10-$20/tháng), chèn quảng cáo tràn màn hình và bắt buộc kết nối mạng mới dùng được. Người tập gym/giảm cân muốn một app đếm calo nhanh gọn, bảo mật dữ liệu trên máy và không có chi phí ẩn.",
      "clone_strategy": "Đóng gói mã nguồn openCalory thành App Android Native offline hoàn chỉnh. Thêm sẵn cơ sở dữ liệu món ăn Việt Nam (Phở, Cơm tấm, Bún bò...) offline. Cho phép người dùng nhập API Key Gemini/OpenAI của chính họ (BYOK) để chụp ảnh món ăn và phân tích Macro miễn phí vô thời hạn.",
      "monetization_model": "Bán app dạng Paid ($1.99 trên Google Play) hoặc Freemium (miễn phí ghi chép thủ công, IAP $3.99 mở khóa tính năng AI Meal Scanning & Backup Google Drive).",
      "tech_stack": "Flutter / Kotlin + SQLite + Gemini Flash API (BYOK) + openCalory core logic",
      "risks": "Người dùng phổ thông có thể thấy thao tác lấy API Key Gemini hơi phức tạp; cần làm video hướng dẫn 3 bước đơn giản ngay trong app.",
      "score_total": 88,
      "score_pain": 18,
      "score_money": 17,
      "score_mvp": 17,
      "score_competition": 18,
      "score_clone": 18,
      "created_at": "2026-12-10T04:48:26Z",
      "updated_at": "2026-12-10T04:48:26Z",
      "source_signal_ids": [
        "81dc02627f485f5a0c7b"
      ],
      "customer_quotes": [
        "Free, self-hostable, offline-first calorie & macro tracker PWA with adaptive TDEE and BYOK AI meal scanning."
      ],
      "mvp_features": [
        "Nhật ký ghi chép Calo & Macro (Protein, Carbs, Fat) hoạt động 100% offline",
        "Thuật toán Adaptive TDEE tự điều chỉnh lượng calo khuyến nghị dựa trên cân nặng hàng tuần",
        "Quét ảnh bữa ăn bằng AI (hỗ trợ nhập Gemini API Key cá nhân)",
        "Cơ sở dữ liệu 500+ món ăn Việt Nam & món Tây phổ biến sẵn trong máy"
      ],
      "aso_seo_keywords": [
        "offline calorie counter",
        "đếm calo không quảng cáo",
        "macro tracker BYOK AI",
        "tính calo món ăn việt nam"
      ]
    },
    {
      "id": "6f2e6b375f048a0a13",
      "title": "PocketStudio — App Vẽ & Minh Họa Chuyên Nghiệp Cho Android (Procreate Alternative)",
      "tagline": "Trải nghiệm vẽ kĩ thuật số mượt mà như Procreate dành riêng cho máy tính bảng & điện thoại Android",
      "platform": "Android App",
      "opportunity_type": "iOS Port Gap",
      "market": "Global (US)",
      "source_bot": "store_clone_bot",
      "source_name": "App Store US (top-paid)",
      "source_url": "https://apps.apple.com/us/app/procreate-pocket/id916366645?uo=2",
      "pain_summary": "Procreate Pocket và Procreate là chuẩn mực app vẽ trên iOS mang lại hàng triệu USD, nhưng nhà phát triển tuyên bố không bao giờ làm bản Android. Hàng triệu người dùng Android tìm kiếm 'android alternative to procreate' trên Google nhưng các app hiện tại như Infinite Painter hay ibis Paint thường quá rối rắm, dính quảng cáo ép buộc hoặc tính phí subscription đắt đỏ.",
      "clone_strategy": "Clone lại giao diện tối giản (minimalist UI), cảm ứng vẽ bút Stylus/S-Pen độ trễ thấp và hệ thống layer/brush mượt như Procreate. Loại bỏ hoàn toàn mô hình đăng ký hàng tháng, bán bản mở khóa trọn đời với giá rẻ hơn iOS ($3.99 - $4.99).",
      "monetization_model": "Freemium: Tải miễn phí dùng 3 cọ + 3 layer cơ bản; Mua gói IAP Pro 1 lần ($4.99) để mở khóa trọn đời toàn bộ cọ, layer không giới hạn và xuất file PSD.",
      "tech_stack": "Kotlin + Jetpack Compose + Canvas/OpenGL ES (hoặc C++ Skia Engine) + Android Stylus API",
      "risks": "Tối ưu hiệu năng rendering đồ họa trên nhiều dòng máy Android giá rẻ đòi hỏi làm chủ C++/OpenGL.",
      "score_total": 88,
      "score_pain": 19,
      "score_money": 18,
      "score_mvp": 15,
      "score_competition": 17,
      "score_clone": 19,
      "created_at": "2026-12-10T04:42:18Z",
      "updated_at": "2026-12-10T04:42:18Z",
      "source_signal_ids": [
        "fa3f1f5d9d1dda22ffc8"
      ],
      "customer_quotes": [
        "android alternative to procreate",
        "best android app for drawing with pen",
        "I need a simple, powerful drawing app on Android without subscription"
      ],
      "mvp_features": [
        "Hệ thống Brush tùy chỉnh có hỗ trợ lực nhấn Stylus/S-Pen",
        "Quản lý Layer thông minh (Blend modes, Alpha Lock, Clipping Mask)",
        "Công cụ phối màu Palette, Eyedropper và tô màu nhanh QuickFill",
        "Xuất file PNG nét cao, PSD hoặc đếm Timelapse quá trình vẽ"
      ],
      "aso_seo_keywords": [
        "procreate for android",
        "android alternative to procreate",
        "drawing app for android stylus",
        "s-pen drawing app"
      ]
    },
    {
      "id": "23cf6c4c85cea4604b",
      "title": "RetroPod — Trình Phát Nhạc Vòng Xoay Cổ Điển Cho Android",
      "tagline": "Sống lại ký ức nghe nhạc đĩa quay iPod Classic với phản hồi rung haptic chân thực và bộ phát nhạc offline",
      "platform": "iOS -> Android Port",
      "opportunity_type": "iOS Port Gap",
      "market": "Global (US)",
      "source_bot": "store_clone_bot",
      "source_name": "App Store US (top-paid)",
      "source_url": "https://apps.apple.com/us/app/ivypod/id6823045499?uo=2",
      "pain_summary": "App IvyPod đang đứng #9 Top-Paid iOS US nhờ đánh trúng tâm lý hoài niệm (nostalgia) giao diện vòng xoay ClickWheel của iPod Classic. Trên Android, nhu cầu nghe nhạc offline và tìm kiếm 'best android app for playing music files' rất lớn nhưng thiếu một trình phát nhạc có hiệu ứng thị giác & phản hồi xúc giác đỉnh cao như IvyPod.",
      "clone_strategy": "Port nguyên vẹn trải nghiệm xoay bánh xe ClickWheel có tiếng kêu 'click' và hiệu ứng rung Haptics tỉ mỉ. Cho phép quét thư viện nhạc MP3/FLAC nội bộ kết hợp kết nối Spotify/YouTube Music API.",
      "monetization_model": "Miễn phí tính năng phát nhạc cơ bản có banner nhỏ AdMob; Mua đứt gói Pro $2.99 để đổi màu Skin cao cấp, tắt QC và mở hiệu ứng Haptics nâng cao.",
      "tech_stack": "Kotlin + Jetpack Compose + ExoPlayer + Vibrator/Haptics API",
      "risks": "Cần tránh vi phạm bản quyền thương hiệu iPod/Apple bằng cách dùng tên và thiết kế cách điệu.",
      "score_total": 88,
      "score_pain": 16,
      "score_money": 17,
      "score_mvp": 19,
      "score_competition": 18,
      "score_clone": 18,
      "created_at": "2026-12-10T04:42:18Z",
      "updated_at": "2026-12-10T04:42:18Z",
      "source_signal_ids": [
        "af46ec0f3c89b7f45311"
      ],
      "customer_quotes": [
        "Listen to your music collection through an interface inspired by the classic music players of the past",
        "best android app for playing music files",
        "offline music app for android free download"
      ],
      "mvp_features": [
        "Giao diện mô phỏng vỏ kim loại/nhựa iPod Classic & ClickWheel vật lý",
        "Phản hồi rung haptic chân thực từng nấc xoay và âm thanh clicky",
        "Trình phát nhạc Offline hỗ trợ quét nhanh file MP3, FLAC, AAC trong máy",
        "Tùy chỉnh skin giao diện (Bạc, Đen, U2 Edition, Trong suốt)"
      ],
      "aso_seo_keywords": [
        "ipod classic player android",
        "clickwheel music player",
        "retropod android",
        "offline music player with haptics"
      ]
    },
    {
      "id": "3b80ed03a4585ea511",
      "title": "ShiftLog — Sổ Chấm Công Ca & Tính Lương OT Cá Nhân Offline",
      "tagline": "Theo dõi giờ làm ca, tăng ca OT và tự tính bảng lương chuẩn 100% không lo app công ty lag hay mất dữ liệu",
      "platform": "Android App",
      "opportunity_type": "Clone & Fix",
      "market": "Việt Nam",
      "source_bot": "store_clone_bot",
      "source_name": "Google Play VN Reviews",
      "source_url": "https://play.google.com/store/apps/details?id=vn.greenapp.worktrack",
      "pain_summary": "Người lao động và công nhân thường gặp tình trạng app chấm công doanh nghiệp (như Tanca, FastWork) quá lag, load 5-10 phút không xong, chọn ngày giờ OT bị lỗi làm mất công/thiếu lương. Họ cần một công cụ ghi nhận ca làm việc và tính tiền OT độc lập để đối soát với nhân sự cuối tháng.",
      "clone_strategy": "Tạo app chấm công cá nhân thuần Offline. Loại bỏ hoàn toàn server phụ thuộc, cho phép 1-chạm ghi nhận giờ vào/ra ca, tự động áp hệ số OT (x1.5, x2.0, x3.0), xuất file Excel chi tiết để chụp gửi HR đối soát khi app công ty bị lỗi.",
      "monetization_model": "Freemium: Miễn phí theo dõi 2 ca/tuần + AdMob Banner. Mua gói Pro $2.99 (79k VNĐ) mua đứt trọn đời để mở khóa không giới hạn ca, xuất file Excel và sao lưu Google Drive.",
      "tech_stack": "Kotlin + Jetpack Compose + Room Database + Apache POI (xuất Excel local)",
      "risks": "Người dùng nhầm lẫn app này với app chấm công bắt buộc của doanh nghiệp. Cách né: Ghi rõ 'Sổ Tay Theo Dõi Lương OT Cá Nhân' ngay trên icon và tên app.",
      "score_total": 88,
      "score_pain": 18,
      "score_money": 17,
      "score_mvp": 19,
      "score_competition": 16,
      "score_clone": 18,
      "created_at": "2026-12-10T04:42:18Z",
      "updated_at": "2026-12-10T04:42:18Z",
      "source_signal_ids": [
        "dd199a1bf237cca35926"
      ],
      "customer_quotes": [
        "App éo có quên mật khẩu, có đổi mk bằng otp thì không hỗ trợ",
        "Load cực lâu cực chậm, có mỗi việc chấm công thôi cũng đợi load đến 5-10p",
        "App lag vl, t toàn đến sớm mà phải chấm công muộn vì app lag"
      ],
      "mvp_features": [
        "Ghi nhận ca làm việc 1-chạm & nhắc nhở check-in/out qua Notification",
        "Cấu hình lương cứng, phụ cấp và hệ số OT theo giờ/ngày nghỉ",
        "Xem lịch làm việc trực quan kèm tổng số tiền lương dự kiến realtime",
        "Xuất báo cáo chấm công định dạng PDF / Excel gửi Zalo/Email"
      ],
      "aso_seo_keywords": [
        "cham cong ca nhan",
        "tinh luong ot",
        "tinh luong tang ca",
        "so cham cong offline"
      ]
    },
    {
      "id": "a127666b7d94f8ff26",
      "title": "FocusQuiz Locker — Khóa App Nghiện Bằng Bài Tập & Flashcard",
      "tagline": "Khóa TikTok/Instagram/Game cho đến khi giải đúng 3 câu trắc nghiệm thi thử hoặc từ vựng tiếng Anh",
      "platform": "Android App",
      "opportunity_type": "Pain Point Mới",
      "market": "Global + VN",
      "source_bot": "pain_hunter_bot",
      "source_name": "Reddit r/sideproject",
      "source_url": "https://www.reddit.com/r/SideProject/comments/1yh9y4l/i_built_a_free_100_offline_android_app_that_locks/",
      "pain_summary": "Các ứng dụng chặn app thông thường dễ dàng bị gỡ bỏ hoặc bỏ qua vì không có động lực đủ mạnh. Học sinh, sinh viên và người đi làm muốn bớt lướt mạng xã hội nhưng cần một 'ma sát có ích' giúp ôn luyện kiến thức (IELTS, SAT, THPT QG, Từ vựng) mỗi khi định mở app giải trí.",
      "clone_strategy": "Sử dụng Android Accessibility API & UsageStats Manager để bắt sự kiện mở app. Hiển thị màn hình khóa với 3 câu trắc nghiệm (Tùy chọn: Từ vựng IELTS/TOEIC, Công thức Toán/Lý, Kiến thức chung). Thêm bộ chống gian lận (chặn chụp màn hình, chặn chia màn hình).",
      "monetization_model": "Freemium với bộ câu hỏi cơ bản. Gói Pro $4.99 mua đứt mở khóa tính năng tự nhập bộ thẻ Flashcard/Anki cá nhân & thống kê tỷ lệ làm đúng.",
      "tech_stack": "Kotlin + Jetpack Compose + AccessibilityService + Room DB + Android WorkManager",
      "risks": "Android OS thường kill AccessibilityService trên một số dòng máy (Xiaomi/Oppo). Né bằng cách tích hợp hướng dẫn cấp quyền Auto-start chi tiết.",
      "score_total": 87,
      "score_pain": 18,
      "score_money": 16,
      "score_mvp": 17,
      "score_competition": 18,
      "score_clone": 18,
      "created_at": "2026-12-10T04:48:26Z",
      "updated_at": "2026-12-10T04:48:26Z",
      "source_signal_ids": [
        "0eca00152e25af1be2a8"
      ],
      "customer_quotes": [
        "I got tired of mindlessly opening Instagram while studying... Whenever you try to open a locked app, you have to solve a set of questions first.",
        "Works 100% offline, anti-cheat blocks Google Lens, split screen, pop-up view so you can't cheat."
      ],
      "mvp_features": [
        "Chọn app cần khóa (Mạng xã hội, Game, Browser)",
        "Bộ ngân hàng câu hỏi offline (IELTS Vocabulary, THPT QG, General Quiz) + Tự thêm bộ từ vựng CSV",
        "Cơ chế Chống gian lận (Anti-cheat: chặn Google Lens, Split Screen, Pop-up)",
        "Thời gian xả hơi (Cooldown timer) 10-30 phút sau khi giải đúng trước khi khóa lại"
      ],
      "aso_seo_keywords": [
        "app blocker study quiz",
        "khoa app hoc tu vung",
        "focus app locker offline",
        "khoa tiktok bang bai tap"
      ]
    },
    {
      "id": "602dedc0c5785e8ea7",
      "title": "YoungPhoto Android — App Bố Cục & Filter Chụp Ảnh Chuẩn KOL",
      "tagline": "Khung gợi ý canh góc chụp & bộ lọc màu aesthetic trực tiếp khi bấm máy",
      "platform": "iOS -> Android Port",
      "opportunity_type": "iOS Port Gap",
      "market": "Việt Nam",
      "source_bot": "store_clone_bot",
      "source_name": "App Store VN (top-paid)",
      "source_url": "https://apps.apple.com/vn/app/youngphoto-aesthetic-camera/id6763737180?uo=2",
      "pain_summary": "App YoungPhoto trên iOS đang đứng Top #3 Paid VN với giá 59.000đ nhờ tính năng hiển thị trực tiếp khung canh bố cục và tone màu hot trend khi chụp. Trên Android hoàn toàn chưa có bản chính chủ hoặc các app tương tự chất lượng cao, tạo khoảng trống cực lớn cho solo dev khai thác thị trường VN.",
      "clone_strategy": "Clone cơ chế đè (overlay) lưới bố cục (quy tắc 1/3, đường dẫn, chân dung) lên CameraX của Android, tích hợp sẵn 15+ LUT màu phong cách Hàn Quốc/Aesthetic. Cho phép chỉnh tone nhanh trước khi bấm chụp.",
      "monetization_model": "Freemium: Mở khóa 4 filter & 3 khung bố cục miễn phí. Trả phí 49.000đ mua đứt (One-time IAP) để mở trọn bộ 20+ filter và tính năng quay video.",
      "tech_stack": "Kotlin + Jetpack Compose + CameraX API + RenderScript/OpenGL for LUT filters",
      "risks": "Cần tối ưu hiệu năng CameraX trên nhiều dòng máy Android giá rẻ để tránh giật lag khi render filter real-time.",
      "score_total": 87,
      "score_pain": 16,
      "score_money": 17,
      "score_mvp": 18,
      "score_competition": 18,
      "score_clone": 18,
      "created_at": "2026-12-10T04:42:18Z",
      "updated_at": "2026-12-10T04:42:18Z",
      "source_signal_ids": [
        "df810125a8e5f9e7e664"
      ],
      "customer_quotes": [
        "App trả phí 59.000đ lọt Top #3 iOS VN chứng minh người dùng trẻ rất sẵn lòng trả tiền mua công cụ chụp ảnh đẹp dễ dùng",
        "Người chụp không biết canh góc, cần đường lưới guide trực tiếp trên màn hình camera"
      ],
      "mvp_features": [
        "CameraX xem trước thời gian thực với filter màu LUT",
        "Thư viện 12 khung bố cục đè lên màn hình chụp (Overlay Grid Guide)",
        "Chỉnh nhanh độ sáng, tương phản, hạt film (grain)",
        "Lưu ảnh chất lượng cao không đính watermark"
      ],
      "aso_seo_keywords": [
        "app chụp ảnh aesthetic",
        "bố cục chụp ảnh đẹp",
        "filter chụp ảnh tone hàn quốc",
        "camera canh góc chụp"
      ]
    },
    {
      "id": "12a1935a4852beab7f",
      "title": "CleanScan — Quét PDF Offline Không Quảng Cáo Ép & Không Watermark",
      "tagline": "Ứng dụng quét tài liệu siêu tốc, xử lý 100% offline, xuất PDF nét không dán logo",
      "platform": "Android App",
      "opportunity_type": "Clone & Fix",
      "market": "Global + VN",
      "source_bot": "store_clone_bot",
      "source_name": "Google Play US Reviews",
      "source_url": "https://play.google.com/store/apps/details?id=com.intsig.camscanner",
      "pain_summary": "CamScanner (500M+ tải) bị người dùng chửi thậm tệ vì lừa đảo dùng thử 3 ngày trừ tiền ngay lập tức, quảng cáo tràn ngập 10 QC/lần dùng, quảng cáo độc hại chứa mã độc và bắt đăng ký tài khoản mới cho xuất file không watermark.",
      "clone_strategy": "Sử dụng Google ML Kit Document Scanner có sẵn của Android (miễn phí, tự cắt lề, làm sáng cực nét). Bỏ hoàn toàn bắt đăng nhập, chạy offline 100%, không chèn watermark ở bản miễn phí.",
      "monetization_model": "Banner AdMob nhẹ ở góc dưới màn hình chính + Gói Pro $3.99 (hoặc 49.000đ VN) mua đứt xóa sạch QC & thêm tính năng ký tên PDF/OCR chữ.",
      "tech_stack": "Kotlin + Jetpack Compose + Google ML Kit Document Scanner API + Room DB",
      "risks": "Từ khóa ngách Scan PDF cạnh tranh cao, cần tập trung SEO từ khóa 'Offline No Watermark' và 'Privacy First'.",
      "score_total": 87,
      "score_pain": 19,
      "score_money": 18,
      "score_mvp": 17,
      "score_competition": 15,
      "score_clone": 18,
      "created_at": "2026-12-10T04:42:18Z",
      "updated_at": "2026-12-10T04:42:18Z",
      "source_signal_ids": [
        "c7fb9ab0b4b775b4b9b8"
      ],
      "customer_quotes": [
        "Click vào dùng thử 3 ngày FREE bị trừ ngay lập tức tiền đăng ký!",
        "Too much ads, it can not let you do anything without showing you at least 10 ads",
        "Ads most of the time are unskippable and just ruin the whole quick scan"
      ],
      "mvp_features": [
        "Tự động phát hiện mép giấy & làm rõ chữ (ML Kit Document Scanner)",
        "Gộp nhiều trang thành 1 file PDF hoặc ảnh JPG",
        "Bộ lọc màu trắng đen/tăng độ tương phản cho tài liệu",
        "Lưu local & chia sẻ trực tiếp qua Zalo/Drive/Email"
      ],
      "aso_seo_keywords": [
        "offline pdf scanner no watermark",
        "quet tai lieu pdf khong quang cao",
        "camscanner alternative offline",
        "scan phap ly khong logo"
      ]
    },
    {
      "id": "192e360c9e71bfbcda",
      "title": "SimpleMile — Quản Lý Số KM & Chi Phí Xe Công Tác Mua Đứt",
      "tagline": "Tự động ghi chép hành trình lái xe để trừ thuế, không thu phí tháng cắt cổ",
      "platform": "Android App",
      "opportunity_type": "Clone & Fix",
      "market": "Global (US)",
      "source_bot": "store_clone_bot",
      "source_name": "Google Play US Reviews",
      "source_url": "https://play.google.com/store/apps/details?id=com.mobiledatalabs.mileiq",
      "pain_summary": "Các app hàng đầu như MileIQ và TripLog vừa tăng giá thuê bao điên rồ (lên đến $139.99/năm), tự động khóa dữ liệu của khách khi hết hạn đăng ký và gặp lỗi không tự động ghi lại chuyến đi khi bắt đầu di chuyển.",
      "clone_strategy": "Tạo app theo dõi hành trình đơn giản qua GPS Background Service kết hợp Activity Recognition API (nhận biết khi ngồi xe ô tô). Cam kết không thu phí hàng tháng — bán bản trọn đời $14.99 hoặc AdMob miễn phí giới hạn số chuyến.",
      "monetization_model": "Freemium: Miễn phí 30 chuyến/tháng với AdMob. Mua đứt Pro $14.99 (One-time IAP) để theo dõi không giới hạn & xuất file Excel/PDF.",
      "tech_stack": "Kotlin + Fused Location Provider + Activity Recognition API + Room Database",
      "risks": "Tối ưu hóa mức tiêu thụ pin khi ứng dụng chạy ngầm GPS liên tục.",
      "score_total": 87,
      "score_pain": 19,
      "score_money": 19,
      "score_mvp": 15,
      "score_competition": 16,
      "score_clone": 18,
      "created_at": "2026-12-10T04:42:18Z",
      "updated_at": "2026-12-10T04:42:18Z",
      "source_signal_ids": [
        "5cf061a1c4d42266f2f6"
      ],
      "customer_quotes": [
        "Raising price by 87.5%?! $139.99 per year? You have lost your mind!",
        "They charge you for a year then block you from those records you paid for after subscription ended.",
        "Doesn’t start automatically despite settings adjustments... FULL OF ADS."
      ],
      "mvp_features": [
        "Tự động bật GPS ghi nhận chuyến đi khi phát hiện di chuyển bằng ô tô",
        "Phân loại 1-chạm: Chuyến đi Cá Nhân vs Công Việc (Business/Personal)",
        "Tính toán tổng số tiền khấu trừ thuế theo chuẩn IRS US",
        "Xuất báo cáo PDF / CSV chuẩn nộp kế toán"
      ],
      "aso_seo_keywords": [
        "mileage tracker one time payment",
        "offline mileage log irs",
        "simple trip log expense",
        "mileiq alternative no subscription"
      ]
    },
    {
      "id": "8d94deffa4414ca7fb",
      "title": "Sổ Thu Chi Offline — Quản Lý Tiền Cá Nhân Không Khóa Dữ Liệu",
      "tagline": "Ghi chép thu chi 100% offline, không bắt đăng ký tài khoản, không khóa tính năng cơ bản",
      "platform": "Android App",
      "opportunity_type": "Clone & Fix",
      "market": "Việt Nam",
      "source_bot": "store_clone_bot",
      "source_name": "Google Play VN Reviews",
      "source_url": "https://play.google.com/store/apps/details?id=com.bookmark.money",
      "pain_summary": "Money Lover bị người dùng VN tẩy chay vì giá bản VIP/Subscription quá đắt, khóa xem lại lịch sử giao dịch cũ nếu không trả tiền, và các bản cập nhật gần đây liên tục dính lỗi làm loạn số dư giữa các ví.",
      "clone_strategy": "Tạo app quản lý chi tiêu cực kỳ tối giản, lấy cảm hứng từ các app offline Nhật Bản. Toàn bộ dữ liệu lưu local trên máy (Room DB), hỗ trợ backup qua Google Drive cá nhân của người dùng. Không có server trung gian, không lo sập hay mất dữ liệu.",
      "monetization_model": "AdMob Banner/Native tiết chế nhẹ nhàng. Gói Pro 69.000đ mua đứt bỏ quảng cáo + tạo không giới hạn ví & danh mục.",
      "tech_stack": "Kotlin + Jetpack Compose + Room DB + Google Drive REST API (for backup)",
      "risks": "Người dùng Việt Nam hay quên sao lưu dữ liệu khi đổi máy, cần có tính năng nhắc nhở Auto-backup vào Drive.",
      "score_total": 87,
      "score_pain": 18,
      "score_money": 16,
      "score_mvp": 18,
      "score_competition": 17,
      "score_clone": 18,
      "created_at": "2026-12-10T04:42:18Z",
      "updated_at": "2026-12-10T04:42:18Z",
      "source_signal_ids": [
        "fbe18fa35bb2763e5bf3"
      ],
      "customer_quotes": [
        "Bản free gần như không dùng được, lock hầu hết mọi thứ qua bản premium.",
        "Nếu ko nộp tiền nó sẽ khóa và ko xem lại được chi tiết chi tiêu đã sử dụng.",
        "Update lỗi tùm lum, tự copy giao dịch ở những ví khác ra cho nhau làm dư 148 triệu."
      ],
      "mvp_features": [
        "Nhập thu/chi 3 giây với bàn phím tích hợp máy tính",
        "Quản lý nhiều ví (Tiền mặt, Tài khoản ngân hàng, Thẻ tín dụng)",
        "Báo cáo biểu đồ tròn/cột trực quan theo tháng & danh mục",
        "Sao lưu & khôi phục 1-chạm qua Google Drive cá nhân hoặc xuất Excel"
      ],
      "aso_seo_keywords": [
        "quan ly chi tieu cá nhan offline",
        "so thu chi khong quang cao",
        "app quan ly tien bao mat",
        "thay the money lover offline"
      ]
    },
    {
      "id": "fa82a8a5c70529869c",
      "title": "QuickRec — Ghi Âm Tức Thì Không Quảng Cáo Ép Mở App",
      "tagline": "Bấm ghi âm trong 0.5s từ Widget, không bao giờ hiện quảng cáo ngáng đường lúc khẩn cấp",
      "platform": "Android App",
      "opportunity_type": "Clone & Fix",
      "market": "Global (US)",
      "source_bot": "store_clone_bot",
      "source_name": "Google Play US Reviews",
      "source_url": "https://play.google.com/store/apps/details?id=com.coffeebeanventures.easyvoicerecorder",
      "pain_summary": "Easy Voice Recorder (100M+ tải) vừa thay đổi cấu trúc quảng cáo cực kỳ ức chế: quảng cáo hiện ngay lập tức khi người dùng vừa bật app định bấm ghi âm cuộc hẹn/bác sĩ/bài giảng, làm lỡ mất khoảnh khắc quan trọng.",
      "clone_strategy": "Tối ưu cho tốc độ và sự tiện lợi: Đảm bảo khi mở app hoặc bấm Quick Tile / Widget là ghi âm NGAY LẬP TỨC. Tuyệt đối KHÔNG bao giờ đặt quảng cáo trước hoặc trong lúc bắt đầu ghi âm (chỉ đặt banner tĩnh ở danh sách file lưu).",
      "monetization_model": "AdMob Banner nhỏ ở màn hình danh sách file đã ghi. Gói Pro $2.99 mua đứt xóa sạch QC & thêm tính năng cắt chỉnh file ghi âm.",
      "tech_stack": "Kotlin + Android AudioRecord/MediaRecorder + Jetpack Glance (Widgets) + On-device Speech API",
      "risks": "Cần đảm bảo xử lý foreground service ghi âm mượt mà trên các dòng máy tùy biến pin nặng như Xiaomi/Samsung.",
      "score_total": 87,
      "score_pain": 18,
      "score_money": 16,
      "score_mvp": 19,
      "score_competition": 16,
      "score_clone": 18,
      "created_at": "2026-12-10T04:42:18Z",
      "updated_at": "2026-12-10T04:42:18Z",
      "source_signal_ids": [
        "f49f4b4d1ba9f7986dd2"
      ],
      "customer_quotes": [
        "Having to navigate an ad just when I want to start recording my doctor is incredibly inconvenient. Put it AFTER I STOP!!!",
        "Constantly runs ads while doing anything... relentless ads. Sad.",
        "Seems to never stop recording, turns itself on in background."
      ],
      "mvp_features": [
        "Ghi âm 1-chạm từ Quick Settings Tile trên thanh thông báo hoặc Widget màn hình chính",
        "Định dạng mã hóa âm thanh chất lượng cao (M4A/WAV) và lọc tiếng ồn",
        "Tự động ngắt khoảng lặng (Skip Silence)",
        "Chuyển âm thanh thành văn bản (Speech-to-Text) bằng Android On-device Speech Recognizer"
      ],
      "aso_seo_keywords": [
        "instant voice recorder widget",
        "quick audio recorder no ads",
        "offline dictaphone speech to text",
        "easy voice recorder alternative"
      ]
    },
    {
      "id": "f4572daa661b408f47",
      "title": "PickleScore & BoardPay — App Tính Điểm Pickleball & Tính Tiền Đánh Bài Offline",
      "tagline": "Bộ công cụ tính điểm trận đấu Pickleball, Bida và chia tiền bài phạt cực nhanh không cần Wifi",
      "platform": "Android App",
      "opportunity_type": "Pain Point Mới",
      "market": "Việt Nam",
      "source_bot": "demand_radar_bot",
      "source_name": "Google Autocomplete (VN)",
      "source_url": "https://www.google.com/search?q=app+t%C3%ADnh",
      "pain_summary": "Xu hướng chơi Pickleball, Bida và các trò chơi nhóm (Tiến lên, Xì dách, Poker) tại VN tăng vọt. Người chơi liên tục tìm kiếm app tính điểm và tính tiền phạt, nhưng các app hiện tại rác quảng cáo popup video làm gián đoạn cuộc chơi, giao diện phức tạp hoặc bắt tạo tài khoản.",
      "clone_strategy": "Tích hợp 3 chế độ đếm điểm phổ biến nhất vào 1 app siêu nhẹ: Pickleball Scoreboard (hiển thị giao diện to ngang màn hình), Bida Counter, và Bảng Tải/Tính Tiền Đánh Bài (tự cân bằng thu chi giữa các người chơi). Offline 100%, thao tác chạm to rõ.",
      "monetization_model": "Banner AdMob nằm dưới đáy màn hình không che nút bấm + Rewarded Ad để mở hiệu ứng âm thanh/giao diện đẹp. Gói $1.99 xóa QC trọn đời.",
      "tech_stack": "Flutter / Kotlin + SQLite + Text-To-Speech API có sẵn của Android",
      "risks": "Chính sách Google Play về ứng dụng bài bạc. Cách né: Đổi ngôn ngữ UI thành 'Bảng đếm điểm nhóm / Boardgame Score Tracker', tuyệt đối không dùng từ ngữ cá độ cờ bạc.",
      "score_total": 86,
      "score_pain": 17,
      "score_money": 16,
      "score_mvp": 19,
      "score_competition": 18,
      "score_clone": 16,
      "created_at": "2026-12-10T04:42:18Z",
      "updated_at": "2026-12-10T04:42:18Z",
      "source_signal_ids": [
        "c9661e54626ba74b35df"
      ],
      "customer_quotes": [
        "Cụm từ khóa tìm kiếm hot: 'app tính điểm pickleball', 'app tính tiền đánh bài', 'app tính điểm bida'"
      ],
      "mvp_features": [
        "Bảng điểm Pickleball giao diện ngang, font to rõ, đọc tỷ số bằng giọng nói tiếng Việt",
        "Bộ tính tiền đánh bài Tiến lên / Xì dách: nhập phạt/thắng, tự động tính tổng nợ/nhận của từng người",
        "Lưu lịch sử trận đấu và chia sẻ ảnh kết quả thắng/thua lên mạng xã hội",
        "Chế độ Bida phỏm/nhà nghề đếm lượt cơ"
      ],
      "aso_seo_keywords": [
        "app tinh diem pickleball",
        "app tinh tien danh bai",
        "dem diem bida",
        "bang diem danh bai offline"
      ]
    },
    {
      "id": "df56b4b64dbfaeef26",
      "title": "DailyMoney — Quản Lý Chi Tiêu Offline Theo Ngày",
      "tagline": "Sổ thu chi tối giản tập trung vào lịch xem chi tiêu từng ngày, không ép liên kết ngân hàng",
      "platform": "Android App",
      "opportunity_type": "Clone & Fix",
      "market": "Global + VN",
      "source_bot": "store_clone_bot",
      "source_name": "Google Play VN Reviews",
      "source_url": "https://play.google.com/store/apps/details?id=com.happy.money_manager",
      "pain_summary": "Các app quản lý chi tiêu nửa triệu lượt tải trên Play Store bị người dùng chửi thậm tệ vì thiếu góc nhìn chi tiêu theo từng ngày (chỉ xem được tổng tuần/tháng), đòi tiền đăng ký hằng tháng quá đắt và lỗi không khôi phục được gói mua.",
      "clone_strategy": "Tạo app quản lý chi tiêu Offline-first với giao diện Calendar/Timeline là màn hình chính. Người dùng bấm vào bất kỳ ngày nào trong tháng là thấy ngay lịch sử thu chi của ngày đó. Khóa dữ liệu bằng vân tay local.",
      "monetization_model": "Freemium: Sử dụng đầy đủ tính năng cốt lõi. Gói Pro $3.99 one-time purchase để xóa quảng cáo, mở khóa xuất báo cáo PDF và bảo mật Biometric.",
      "tech_stack": "Android Kotlin + Jetpack Compose + Room DB + Google Drive REST API",
      "risks": "Thị trường app chi tiêu cạnh tranh cao. Cách né: Đánh trúng ngách 'Calendar View Offline' và cam kết 'Mua 1 lần dùng mãi mãi' (No Subscription).",
      "score_total": 85,
      "score_pain": 17,
      "score_money": 17,
      "score_mvp": 18,
      "score_competition": 16,
      "score_clone": 17,
      "created_at": "2026-12-10T04:42:18Z",
      "updated_at": "2026-12-10T04:42:18Z",
      "source_signal_ids": [
        "e7505ab2651594c5783b"
      ],
      "customer_quotes": [
        "Thiếu mất mục chi tiêu hiển thị theo ngày, không xem dc ngày hôm qua hôm nay, chỉ xem đc tuần trước tuần này và tháng trước tháng này, quá thiếu xót",
        "Lấy tiền thì nhanh lắm, khôi phục mua hàng thì lỗi"
      ],
      "mvp_features": [
        "Giao diện Lịch (Calendar View) trực quan: Mỗi ngày hiển thị tổng thu/chi ngay trong ô lịch",
        "Nhập giao dịch siêu nhanh dưới 3 giây với bàn phím số tích hợp máy tính",
        "Biểu đồ phân tích danh mục thu chi dạng hình tròn / cột đơn giản",
        "Backup & Restore file mã hóa lên Google Drive cá nhân"
      ],
      "aso_seo_keywords": [
        "quan ly chi tieu offline",
        "daily expense tracker calendar",
        "so thu chi theo ngay",
        "money manager offline"
      ]
    },
    {
      "id": "e3469f3ccc53f85ad1",
      "title": "WhisperLite — Ghi Âm & Bóc Băng AI Offline 100%",
      "tagline": "Chuyển giọng nói thành văn bản trực tiếp trên điện thoại bằng Whisper AI local, không tốn tiền API",
      "platform": "Android App",
      "opportunity_type": "Wrapper / Tool SEO",
      "market": "Global (US)",
      "source_bot": "launch_wrapper_bot",
      "source_name": "Dev.to #android",
      "source_url": "https://dev.to/codenameone/run-an-llm-and-whisper-on-the-phone-with-no-server-bill-d2m",
      "pain_summary": "Người dùng cần bóc băng cuộc họp, bài giảng hoặc phỏng vấn nhưng sợ lộ dữ liệu riêng tư khi tải file lên cloud, hoặc ngán ngẩm với các app bắt trả phí duy trì server hằng tháng đắt đỏ ($10-20/tháng).",
      "clone_strategy": "Tích hợp mô hình OpenAI Whisper quantized (bản tiny/base ~75MB-140MB) chạy trực tiếp bằng C++ (whisper.cpp) trên Android chip ARM. Đảm bảo 100% offline, không cần server backend.",
      "monetization_model": "Cho bóc băng miễn phí file ngắn (< 5 phút). Gói Pro $9.99 mua đứt (hoặc $1.99/tháng) để tải model Whisper cao cấp hơn (Base/Small) và bóc băng file dài không giới hạn.",
      "tech_stack": "Android Kotlin + NDK (C++) + whisper.cpp + Local Room DB",
      "risks": "Dung lượng app lớn do chứa weight model và máy cấu hình thấp chạy chậm. Cách né: Cho phép người dùng chọn tải model phù hợp (Tiny 75MB hay Base 142MB) sau khi cài app.",
      "score_total": 85,
      "score_pain": 18,
      "score_money": 18,
      "score_mvp": 16,
      "score_competition": 17,
      "score_clone": 16,
      "created_at": "2026-12-10T04:42:18Z",
      "updated_at": "2026-12-10T04:42:18Z",
      "source_signal_ids": [
        "a85e162decc2cd34e850"
      ],
      "customer_quotes": [
        "Run an LLM and Whisper on the Phone, With No Server Bill... The whisper cn1lib transcribes speech offline."
      ],
      "mvp_features": [
        "Ghi âm cuộc họp / bài giảng và bóc băng văn bản tức thì offline",
        "Nhập file audio (MP3, WAV, M4A) có sẵn để chuyển thành text",
        "Tự động chia đoạn văn bản kèm mốc thời gian (Timestamps)",
        "Tóm tắt nội dung văn bản bằng mô hình LLM nhỏ gọn (Phi-3 / Gemma local)"
      ],
      "aso_seo_keywords": [
        "offline voice to text",
        "whisper ai transcribe android",
        "offline audio transcription",
        "speech to text offline"
      ]
    },
    {
      "id": "7c43a6fe397957da5d",
      "title": "LocalWebTools — Bộ Công Cụ PDF & Media Client-Side Siêu Tốc",
      "tagline": "Nén PDF, cắt video, tách nhạc MP3, xóa phông ảnh 100% xử lý tại trình duyệt — Không mất dung lượng, không lo lộ dữ liệu",
      "platform": "WebApp / PWA",
      "opportunity_type": "Wrapper / Tool SEO",
      "market": "Global (US)",
      "source_bot": "demand_radar_bot",
      "source_name": "Google Autocomplete (US)",
      "source_url": "https://www.google.com/search?q=free+online+tool+to",
      "pain_summary": "Hàng triệu lượt tìm kiếm mỗi ngày về 'free online tool to reduce pdf/merge video/extract audio'. Các trang hiện tại như Smallpdf, ILovePDF bị giới hạn lượt dùng, bắt trả phí tháng đắt đỏ, ép tạo tài khoản và bắt upload file lên server gây lo ngại lộ tài liệu mật.",
      "clone_strategy": "Tạo WebApp PWA sử dụng công nghệ WebAssembly (Wasm) để chạy toàn bộ thuật toán nén/cắt/gộp trực tiếp trên CPU trình duyệt người dùng. Trang web load cực nhanh, không tốn chi phí server lưu trữ, riêng tư 100%. Mỗi tool dựng 1 landing page chuẩn SEO.",
      "monetization_model": "Google AdSense hiển thị banner tối ưu CTR xung quanh khu vực kéo thả file. Nút 'Buy Me A Coffee' / Gói Pro $9.99 mua đứt bản Desktop App (Electron/Tauri).",
      "tech_stack": "Next.js / Vite + TailwindCSS + FFmpeg.wasm + pdf-lib + WebAssembly",
      "risks": "Cạnh tranh SEO khốc liệt với các trang web lâu đời. Né bằng cách đánh vào long-tail keywords 'no upload server', 'privacy first', 'unlimited free'.",
      "score_total": 84,
      "score_pain": 17,
      "score_money": 17,
      "score_mvp": 18,
      "score_competition": 15,
      "score_clone": 17,
      "created_at": "2026-12-10T04:48:26Z",
      "updated_at": "2026-12-10T04:48:26Z",
      "source_signal_ids": [
        "165333c82ed8d0da82db"
      ],
      "customer_quotes": [
        "free online tool to combine pdf files",
        "free online tool to reduce pdf file size",
        "free online tool to extract audio from video",
        "free online tool to remove background from image"
      ],
      "mvp_features": [
        "Tool gộp & giảm dung lượng PDF (sử dụng pdf-lib Wasm)",
        "Tool tách nhạc MP3 & Cắt Video (sử dụng FFmpeg.wasm)",
        "Tool cắt/thay đổi kích thước ảnh hộ chiếu (Passport Photo Maker)",
        "Chạy PWA offline hoàn toàn sau lần load đầu tiên"
      ],
      "aso_seo_keywords": [
        "free online pdf merger offline",
        "compress pdf browser only",
        "extract audio from video no upload",
        "free online passport photo maker"
      ]
    },
    {
      "id": "7114c2681cf2500045",
      "title": "SlowFade Blocker — Giảm Nghiện Điện Thoại Bằng Ma Sát Tăng Dần",
      "tagline": "Không khóa cứng ép buộc. Làm ứng dụng nghiện chạy chậm dần, chuyển trắng đen để bạn tự chán và tự thoát",
      "platform": "Android App",
      "opportunity_type": "Pain Point Mới",
      "market": "Global (US)",
      "source_bot": "pain_hunter_bot",
      "source_name": "Reddit r/sideproject",
      "source_url": "https://www.reddit.com/r/SideProject/comments/1yh9utn/i_was_tired_of_app_blockers_treating_adults_like/",
      "pain_summary": "Các app blocker truyền thống dùng bức tường chặn đứng (blocking wall) khiến người dùng cảm thấy bị gò bó như trẻ con, dẫn đến phản ứng ngược là gỡ cài đặt app blocker sau vài ngày. Người trưởng thành cần một phương pháp tinh tế hơn: giảm dần trải nghiệm app nghiện để tâm trí tự mất hứng thú.",
      "clone_strategy": "Tạo app cai nghiện smartphone dựa trên nguyên lý Tâm lý học Hành vi. Thay vì chặn app, ứng dụng sẽ áp dụng ma sát tăng dần theo thời gian lướt: sau 10 phút chuyển màn hình app sang Trắng Đen, sau 15 phút tăng thời gian hoãn đếm ngược (delay 10s trước khi mở lại screen), sau 20 phút giảm âm lượng.",
      "monetization_model": "Freemium: Miễn phí 2 app nghiện. Bản Pro IAP $3.99/năm hoặc $7.99 trọn đời để tùy chỉnh các cấp độ ma sát (Grayscale, Slowdown, Custom Delay).",
      "tech_stack": "Kotlin + Android AccessibilityService + UsageStats + Jetpack DataStore",
      "risks": "Cần quyền Accessibility & Secure Settings (cho Grayscale). Né rủi ro Google Play gỡ app bằng cách giải thích minh bạch trong chính sách quyền riêng tư.",
      "score_total": 84,
      "score_pain": 17,
      "score_money": 16,
      "score_mvp": 18,
      "score_competition": 17,
      "score_clone": 16,
      "created_at": "2026-12-10T04:48:26Z",
      "updated_at": "2026-12-10T04:48:26Z",
      "source_signal_ids": [
        "3b8e46df47cb755109ce"
      ],
      "customer_quotes": [
        "I was tired of app blockers treating adults like kids... existing app blockers don't really help me. It has always been too much or too little friction",
        "gradually degrading the experience of the user in order to help them ease off the app instead of just a blocking wall"
      ],
      "mvp_features": [
        "Cài đặt hạn mức thời gian cho từng nhóm ứng dụng nghiện",
        "Chế độ Trắng Đen tự động (Grayscale filter via Accessibility/Secure Settings)",
        "Màn hình chờ tăng dần (Delay barrier: 5s -> 15s -> 30s trước khi phản hồi tác vụ)",
        "Báo cáo xu hướng thời gian lướt app hàng tuần"
      ],
      "aso_seo_keywords": [
        "smart app blocker friction",
        "digital wellbeing grayscale blocker",
        "cai nghien dien thoai thong minh",
        "gentle screen time limit"
      ]
    },
    {
      "id": "c4ddf82395f2155f6e",
      "title": "LingoPath VN — Luyện Đề TOEIC/IELTS AI & Học Từ Vựng Thuật Toán FSRS",
      "tagline": "Ứng dụng làm đề thi thật TOEIC/IELTS có AI giải thích chi tiết câu sai và ôn từ vựng theo ngắt quãng tối ưu FSRS",
      "platform": "Android App",
      "opportunity_type": "Wrapper / Tool SEO",
      "market": "Việt Nam",
      "source_bot": "launch_wrapper_bot",
      "source_name": "GitHub Trending (WebApp Micro-SaaS/PWA)",
      "source_url": "https://github.com/luohui1/CETPath",
      "pain_summary": "Học sinh, sinh viên Việt Nam ôn thi TOEIC/IELTS gặp khó khăn vì các app luyện đề hiện tại chủ yếu đưa ra đáp án A/B/C/D mà không giải thích chi tiết tại sao sai. Bên cạnh đó, việc học từ vựng bằng Flashcard thông thường không hiệu quả bằng thuật toán ngắt quãng hiện đại FSRS (Free Spaced Repetition Scheduler).",
      "clone_strategy": "Tận dụng tư tưởng kiến trúc open-source CETPath nhưng bản địa hóa 100% cho đề thi TOEIC & IELTS tại Việt Nam. Kết hợp AI (Gemini Flash) làm trợ lý ảo đóng vai giáo viên chấm bài, giải thích đáp án ngữ pháp/từ vựng theo ngữ cảnh đề thi và tích hợp thuật toán FSRS giúp ghi nhớ từ vựng lâu gấp 3 lần Anki.",
      "monetization_model": "AdMob Banner/Rewarded Video khi làm đề thi miễn phí. Gói VIP IAP (49.000 VNĐ/tháng hoặc 199.000 VNĐ/năm) để dùng AI giải thích không giới hạn và tải đề về làm offline.",
      "tech_stack": "Flutter / React Native + SQLite + FSRS Algorithm Engine + Gemini 1.5 Flash API",
      "risks": "Chi phí API AI có thể tăng nếu người dùng hỏi liên tục; cần dùng Gemini 1.5 Flash giá siêu rẻ và cache câu trả lời phổ biến.",
      "score_total": 84,
      "score_pain": 18,
      "score_money": 17,
      "score_mvp": 16,
      "score_competition": 16,
      "score_clone": 17,
      "created_at": "2026-12-10T04:48:26Z",
      "updated_at": "2026-12-10T04:48:26Z",
      "source_signal_ids": [
        "c2546744b6e5f92309e0"
      ],
      "customer_quotes": [
        "AI 驱动的四六级与考研英语真题工具 · 原卷做题、AI 助教讲题与记忆树背词."
      ],
      "mvp_features": [
        "Kho đề thi TOEIC/IELTS mô phỏng thực tế làm trực tiếp trên điện thoại",
        "AI Assistant giải thích chi tiết từng câu hỏi khi người dùng làm sai",
        "Cây ký ức từ vựng (Memory Tree) vận hành bằng thuật toán FSRS tối ưu khoảng cách ôn tập",
        "Thống kê điểm yếu kỹ năng (Listening/Reading/Grammar) theo thời gian thực"
      ],
      "aso_seo_keywords": [
        "luyện đề toeic ai",
        "học từ vựng fsrs",
        "luyện thi ielts có giải thích",
        "app giải đề tiếng anh ai"
      ]
    },
    {
      "id": "ede9e5999880bf7634",
      "title": "DeskCat Companion — Thú Cung Desktop 3D & Mèo Gõ Phím AI",
      "tagline": "Chú mèo 3D tương tác đáng yêu trên màn hình điện thoại Android, nhảy múa khi gõ phím và hỗ trợ trò chuyện AI",
      "platform": "Android App",
      "opportunity_type": "Wrapper / Tool SEO",
      "market": "Global (US)",
      "source_bot": "launch_wrapper_bot",
      "source_name": "GitHub Trending (Android fast-growing)",
      "source_url": "https://github.com/qianyiai/KuroCat",
      "pain_summary": "Dự án KuroCat (Bongo Cat 3D alternative) đang gây bão trên GitHub với hơn 3.200 sao. Giới trẻ và GenZ rất thích các ứng dụng nuôi thú cưng ảo Overlay trên màn hình điện thoại (Desktop Pet Widget) để giải tỏa căng thẳng khi học tập/làm việc nhưng các app hiện tại trên CH Play có đồ họa 2D cũ kỹ.",
      "clone_strategy": "Bọc mã nguồn 3D KuroCat thành một ứng dụng Android System Overlay Widget. Mèo 3D sẽ xuất hiện góc màn hình, phản hồi động tác gõ phím, chạm tay và có chatbot AI thư giãn.",
      "monetization_model": "AdMob Interstitial khi đổi skin/trang phục thú cưng; Bán IAP gói Skin đặc biệt $0.99 - $1.99.",
      "tech_stack": "Flutter / Unity / Filament 3D Engine + Android System Window Overlay API",
      "risks": "Cần cấp quyền 'Draw over other apps' (SYSTEM_ALERT_WINDOW) - một số người dùng cẩn trọng có thể e ngại cấp quyền.",
      "score_total": 84,
      "score_pain": 15,
      "score_money": 16,
      "score_mvp": 18,
      "score_competition": 18,
      "score_clone": 17,
      "created_at": "2026-12-10T04:42:18Z",
      "updated_at": "2026-12-10T04:42:18Z",
      "source_signal_ids": [
        "18cc737679adf0753d9c"
      ],
      "customer_quotes": [
        "Free open-source 3D/2D desktop typing cat & AI companion",
        "best android app for taking notes with cute aesthetic",
        "I want a Bongo Cat screen pet on my Android phone"
      ],
      "mvp_features": [
        "Mô hình Mèo 3D (Bongo Cat style) hiển thị dạng Floating Widget trên ứng dụng khác",
        "Animation phản hồi theo nhịp gõ bàn phím hoặc chạm màn hình",
        "Tùy biến trang phục, phụ kiện và loại thú cưng (Mèo, Chó, Shibainu)",
        "Tích hợp AI Companion trò chuyện ngắn giải tỏa stress"
      ],
      "aso_seo_keywords": [
        "bongo cat android widget",
        "desktop pet overlay android",
        "3d screen companion cat",
        "cute typing cat widget"
      ]
    },
    {
      "id": "5a667b4abe3beb7198",
      "title": "PureFocus — App Blocker & Đồng Hồ Tập Trung Riêng Tư",
      "tagline": "Khóa ứng dụng gây xao lãng cứng cỏi, không đòi tạo tài khoản, không theo dõi dữ liệu",
      "platform": "Android App",
      "opportunity_type": "Clone & Fix",
      "market": "Global (US)",
      "source_bot": "store_clone_bot",
      "source_name": "Google Play US Reviews",
      "source_url": "https://play.google.com/store/apps/details?id=cc.forestapp",
      "pain_summary": "Forest và StayFocused bị phàn nàn nặng nề vì ép tạo tài khoản mới cho dùng, nuốt mất quyền Pro của người mua lâu năm khi cập nhật, thu thập dữ liệu cá nhân xâm phạm quyền riêng tư và giao diện ngày càng rối rắm ép mua gói.",
      "clone_strategy": "Xây dựng ứng dụng Focus Timer + App Blocker chạy hoàn toàn Offline bằng Android UsageStats Manager & Accessibility Service. Không có tính năng đăng ký/đăng nhập tài khoản, đảm bảo 100% riêng tư.",
      "monetization_model": "Freemium: Mở khóa 3 lịch trình khóa app miễn phí + AdMob. Mua đứt Pro $4.99 để khóa không giới hạn & bật Strict Mode không thể phá khóa.",
      "tech_stack": "Kotlin + Android Accessibility API + UsageStatsManager + Room DB",
      "risks": "Chính sách của Google Play kiểm duyệt rất kỹ các ứng dụng dùng Accessibility Service (cần giải trình rõ dùng để chặn app).",
      "score_total": 84,
      "score_pain": 17,
      "score_money": 16,
      "score_mvp": 18,
      "score_competition": 16,
      "score_clone": 17,
      "created_at": "2026-12-10T04:42:18Z",
      "updated_at": "2026-12-10T04:42:18Z",
      "source_signal_ids": [
        "da5aeecaacb7a9fe2bb7"
      ],
      "customer_quotes": [
        "It does not allow users to delete their accounts and steals personal data.",
        "I paid for pro a long time ago... now I no longer have pro, pathetic app.",
        "SPYWARE Invasive Data Harvesting... expect me to pay so much more for what I already paid."
      ],
      "mvp_features": [
        "Đồng hồ Pomodoro tập trung với chế độ Strict Mode (chống hủy giữa chừng)",
        "Khóa chọn lọc các app xã hội (TikTok, Facebook, Games) trong giờ làm việc",
        "Thống kê thời gian On-screen theo ngày/tần suất mở app",
        "White noise sound (Tiếng mưa, quán cafe) phát offline giúp tập trung"
      ],
      "aso_seo_keywords": [
        "offline app blocker privacy",
        "strict focus timer no account",
        "forest alternative no login",
        "screen time limit strict mode"
      ]
    },
    {
      "id": "b1a01d69f05a4cac06",
      "title": "TeleFetch — Telegram Batch & Resumable Downloader",
      "tagline": "Tải hàng loạt video, tài liệu dung lượng lớn từ Telegram channel/group với tốc độ tối đa và khả năng tải tiếp",
      "platform": "Android + Web",
      "opportunity_type": "Wrapper / Tool SEO",
      "market": "Global (US)",
      "source_bot": "launch_wrapper_bot",
      "source_name": "GitHub Trending (Offline/Local-first tools)",
      "source_url": "https://github.com/beautifulrem/tdl-next",
      "pain_summary": "App Telegram chính thức tải file lớn rất dễ bị rớt mạng giữa chừng, ngắt kết nối là phải tải lại từ đầu. Người dùng trên các channel tài liệu/khóa học/phim ảnh tốn rất nhiều thời gian nếu muốn tải hàng loạt file.",
      "clone_strategy": "Đóng gói core thư viện Rust/TDLib (từ dự án tdl-next hot trên GitHub) thành app Android và Web Dashboard có giao diện trực quan. Cho phép chọn hàng loạt tin nhắn chứa file trong channel và tải song song đa luồng có resume khi đứt mạng.",
      "monetization_model": "AdMob Interstitial khi bấm bắt đầu batch download. Gói Premium $4.99/năm hoặc $9.99 mua đứt để mở khóa tải đa luồng tối đa (10 connections) và bỏ quảng cáo.",
      "tech_stack": "Kotlin + Native Rust (với JNI bọc tdl-next) + Jetpack WorkManager",
      "risks": "Bị Telegram giới hạn Rate Limit API nếu request quá dồn dập. Cách né: Cài đặt sẵn cơ chế Smart Throttling / Delay tự động giữa các request.",
      "score_total": 84,
      "score_pain": 17,
      "score_money": 16,
      "score_mvp": 17,
      "score_competition": 16,
      "score_clone": 18,
      "created_at": "2026-12-10T04:42:18Z",
      "updated_at": "2026-12-10T04:42:18Z",
      "source_signal_ids": [
        "16535034a0b445e816d0"
      ],
      "customer_quotes": [
        "A fast, resumable Telegram downloader, uploader and exporter... Command-line tool and full-screen TUI."
      ],
      "mvp_features": [
        "Đăng nhập Telegram qua TDLib an toàn (Local Client API)",
        "Quét và liệt kê toàn bộ media/file trong channel/group theo bộ lọc (Video, Doc, Photo)",
        "Tải đa luồng siêu tốc, tự động resume khi đổi mạng 4G/Wifi",
        "Quản lý file đã tải và tự động xuất ra bộ nhớ máy"
      ],
      "aso_seo_keywords": [
        "telegram downloader android",
        "batch download telegram channel",
        "telegram file downloader resumable",
        "fast telegram media saver"
      ]
    },
    {
      "id": "9c5e238d54d46cf300",
      "title": "UnBroker — Tool Tự Động Xóa Dữ Liệu Cá Nhân Khỏi Data Brokers",
      "tagline": "Tạo & gửi yêu cầu hủy/xóa thông tin cá nhân (GDPR/CCPA Opt-Out) đến 50+ công ty thu thập dữ liệu rác 1-chạm",
      "platform": "WebApp / PWA",
      "opportunity_type": "Wrapper / Tool SEO",
      "market": "Global (US)",
      "source_bot": "launch_wrapper_bot",
      "source_name": "GitHub Trending (CLI/Python wrapper candidates)",
      "source_url": "https://github.com/gary23w/f-ck_data_brokers",
      "pain_summary": "Người dùng Internet ở US/EU liên tục bị gọi điện rác, email quảng cáo vì thông tin bị các bên Data Brokers bán tràn lan. Các dịch vụ thương mại như Incogni hay DeleteMe thu phí tới $10-15/tháng.",
      "clone_strategy": "Bọc script open-source `f-ck_data_brokers` thành một WebApp/PWA cực đơn giản. Người dùng chỉ cần điền tên, email và địa chỉ, ứng dụng tự động sinh template email pháp lý opt-out (GDPR/CCPA) và gửi đồng loạt qua mail client hoặc webhook.",
      "monetization_model": "Freemium WebApp: Miễn phí xóa ở 5 Data Brokers lớn nhất. Trả phí $9.99 (Pay-once) để unlock toàn bộ 50+ brokers và tính năng theo dõi nhắc nhở gửi lại.",
      "tech_stack": "Next.js / React + TailwindCSS + Web Mailto Generator / Postmark API",
      "risks": "Địa chỉ email của broker thay đổi hoặc chặn mail tự động. Cách né: Cập nhật danh sách broker mail định kỳ từ cộng đồng open-source trên GitHub.",
      "score_total": 84,
      "score_pain": 16,
      "score_money": 17,
      "score_mvp": 17,
      "score_competition": 17,
      "score_clone": 17,
      "created_at": "2026-12-10T04:42:18Z",
      "updated_at": "2026-12-10T04:42:18Z",
      "source_signal_ids": [
        "fe54f4e55835eff9bc72"
      ],
      "customer_quotes": [
        "f*ck_data_brokers.py is a free, open-source Python script that sends opt-out and deletion requests to data brokers on your behalf."
      ],
      "mvp_features": [
        "Form nhập thông tin cá nhân cơ bản (chỉ lưu local browser trong LocalStorage)",
        "Danh sách 50+ Data Brokers hàng đầu (Spokeo, Whitepages, Radaris...)",
        "Tự động tạo email Opt-out/Deletion chuẩn pháp lý 1-chạm gửi đi",
        "Bảng theo dõi trạng thái phản hồi từ các Brokers"
      ],
      "aso_seo_keywords": [
        "free data broker removal tool",
        "remove my info from data brokers",
        "gdpr opt out request generator",
        "delete personal info from internet"
      ]
    },
    {
      "id": "5b61f3f0ab720230bb",
      "title": "RivalAI Habit — AI Thách Thức & Giám Sát Thói Quản",
      "tagline": "Trợ lý AI 'đối đầu' không vuốt ve: Khiêu khích, bắt chụp ảnh xác minh và phạt tiền/điểm nếu bạn thất bại",
      "platform": "Android + Web",
      "opportunity_type": "Pain Point Mới",
      "market": "Global (US)",
      "source_bot": "pain_hunter_bot",
      "source_name": "Reddit r/somebodymakethis",
      "source_url": "https://www.reddit.com/r/SomebodyMakeThis/comments/1yfd88n/would_you_actually_use_an_ai_that_doesnt_believe/",
      "pain_summary": "Người dùng chán ngấy các chatbot AI hoặc ứng dụng quản lý thói quen quá ngọt ngào và luôn đồng ý với mọi lý do bào chữa. Khi người dùng hứa dậy sớm lúc 6h sáng hay tập 10,000 bước nhưng bỏ cuộc, không có công cụ nào đứng ra 'thách thức' hay yêu cầu bằng chứng thực tế.",
      "clone_strategy": "Xây dựng AI Habit Companion có tính cách 'Rival/Skeptical' (Thách thức & Nghi ngờ). Khi đặt thói quen (VD: chạy bộ 3km), AI sẽ yêu cầu ảnh chụp màn hình ứng dụng Strava hoặc ảnh check-in phòng gym (phân tích qua Gemini Vision API). AI ghi nhớ mọi lời hứa lèo trong quá khứ để khích bác.",
      "monetization_model": "Freemium: Miễn phí 3 thói quen với mô hình AI tiêu chuẩn. Gói Sub $2.99/tháng hoặc $19.99/năm để dùng Gemini 1.5 Flash Vision không giới hạn + chọn nhân vật AI đối thủ custom.",
      "tech_stack": "Flutter / React Native + Gemini 1.5 Flash API + Supabase / Firebase",
      "risks": "Chi phí Token API nếu người dùng gửi quá nhiều ảnh. Né bằng cách nén ảnh trước khi gửi và dùng mô hình nhẹ như Gemini Flash 1.5.",
      "score_total": 83,
      "score_pain": 16,
      "score_money": 17,
      "score_mvp": 16,
      "score_competition": 18,
      "score_clone": 16,
      "created_at": "2026-12-10T04:48:26Z",
      "updated_at": "2026-12-10T04:48:26Z",
      "source_signal_ids": [
        "e91139741b0d6d5f8711"
      ],
      "customer_quotes": [
        "I got a bit bored of how agreeable most AI chatbots are. No matter what you tell them, they’re almost always supportive. So I thought, what if an AI actually doubted you?",
        "It can call you out, challenge you and make a bet with you. Your phone then verifies whether you actually did it."
      ],
      "mvp_features": [
        "Thiết lập mục tiêu thói quen & chọn mức độ AI 'Cà khịa' (Sarcastic / Strict Coach)",
        "Xác minh hoàn thành bằng hình ảnh (Gemini Vision AI) hoặc GPS Check-in",
        "Hệ thống điểm Rivals: Đánh bại AI để nhận Huy chương, thua sẽ bị AI trêu chọc",
        "Lịch sử theo dõi chuỗi thói quen (Streak tracker) tích hợp bộ nhớ dài hạn của AI"
      ],
      "aso_seo_keywords": [
        "ai habit tracker challenge",
        "strict accountability partner app",
        "ai tracker verify with photo",
        "habits tracker rival ai"
      ]
    },
    {
      "id": "8af965655598dc5a94",
      "title": "InfoMaker Lite — Tạo & Xuất Biểu Đồ Infographic HD Không Khóa Paywall",
      "tagline": "WebApp tinh gọn giúp tạo Infographic & Chart chuyên nghiệp cho newsletter, tải file SVG/PNG HD không dính watermark",
      "platform": "WebApp / PWA",
      "opportunity_type": "Pain Point Mới",
      "market": "Global (US)",
      "source_bot": "pain_hunter_bot",
      "source_name": "Reddit r/saas",
      "source_url": "https://www.reddit.com/r/SaaS/comments/1yh63nj/before_i_pay_is_venngage_worth_it_reviews_and/",
      "pain_summary": "Những người làm Newsletter, Creator và Marketer nhỏ lẻ cần thiết kế 3-5 infographic hoặc biểu đồ mỗi tháng. Các công cụ lớn như Venngage hay Canva thu phí đăng ký tháng đắt đỏ ($15-$30/tháng) và khóa tính năng xuất file chất lượng cao đằng sau paywall, đồng thời quá rườm rà khi chỉ muốn sửa 1 con số trong biểu đồ.",
      "clone_strategy": "Tạo WebApp chuyên biệt cho 'Quick Data Infographics'. Cung cấp 20+ template infographic tối giản, chuẩn tỷ lệ Newsletter/Social Media. Khi chỉnh sửa dữ liệu hay tiêu đề, layout tự động co giãn (auto-responsive text) không làm vỡ giao diện. Cho phép xuất file PNG HD/SVG hoàn toàn miễn phí.",
      "monetization_model": "Freemium: Miễn phí toàn bộ tính năng cốt lõi. Gói One-Time Pass $9.99 (trả 1 lần dùng vĩnh viễn) để mở khóa trọn bộ 100+ template Premium và bộ icon vector độc quyền.",
      "tech_stack": "Next.js + TailwindCSS + Fabric.js / Recharts + Canvas2Image",
      "risks": "Cần thiết kế các template ban đầu thật đẹp và hiện đại để cạnh tranh về mặt thẩm mỹ với Canva.",
      "score_total": 83,
      "score_pain": 17,
      "score_money": 16,
      "score_mvp": 18,
      "score_competition": 16,
      "score_clone": 16,
      "created_at": "2026-12-10T04:48:26Z",
      "updated_at": "2026-12-10T04:48:26Z",
      "source_signal_ids": [
        "10ef5aa20148cabd9324"
      ],
      "customer_quotes": [
        "I make about 6 infographics a month for our newsletter. I use a free tool now, but I’m annoyed since the downloads are locked.",
        "I just wanna know what happens when you change a chart or shorten a heading. Do you have to start over?"
      ],
      "mvp_features": [
        "Kho 20 mẫu Infographic & Chart tối giản cho Newsletter (Bar, Pie, Timeline, Comparison)",
        "Auto-layout Engine: Tự động căn chỉnh bố cục khi thay đổi độ dài văn bản hoặc số liệu",
        "Xuất file độ phân giải cao PNG / SVG / PDF không watermark",
        "Lưu dự án trực tiếp vào LocalStorage của trình duyệt không cần tạo tài khoản"
      ],
      "aso_seo_keywords": [
        "free infographic maker no watermark",
        "newsletter chart generator",
        "venngage alternative free",
        "quick infographic editor"
      ]
    },
    {
      "id": "a0123c350addda8504",
      "title": "DeskDisplay Remote — Biến Điện Thoại Cũ Thành Màn Hình Phụ PC",
      "tagline": "Tận dụng máy Android cũ làm bảng điều khiển để bàn: Theo dõi CPU/RAM, Spotify, Phím tắt & Widget thông minh qua Wi-Fi local",
      "platform": "Android App",
      "opportunity_type": "Wrapper / Tool SEO",
      "market": "Global + VN",
      "source_bot": "pain_hunter_bot",
      "source_name": "Reddit r/somebodymakethis",
      "source_url": "https://www.reddit.com/r/SomebodyMakeThis/comments/1ygvaiy/morty8170emberdeck_a_free_dashboard_for_the_small/",
      "pain_summary": "Nhiều người sở hữu điện thoại/máy tính bảng Android cũ bỏ trống trong ngăn kéo. Họ muốn làm một màn hình phụ trên bàn làm việc để xem thông số phần cứng máy tính, điều khiển nhạc Spotify, xem đồng hồ Pomodoro mà không muốn tốn vài triệu mua thiết bị Stream Deck chuyên dụng.",
      "clone_strategy": "Tạo giải pháp 2 thành phần: Một ứng dụng Android cực gọn nhẹ (chạy mượt trên Android cũ v7.0+) và một ứng dụng khay hệ thống (Tray Agent) trên Windows/Mac. Hai bên kết nối trực tiếp qua Wi-Fi nội bộ bằng WebSocket, hiển thị dashboard cảm ứng tức thì.",
      "monetization_model": "Miễn phí 1 bố cục màn hình cơ bản. Gói Pro IAP $4.99 mua đứt mở khóa không giới hạn trang Widget, giao diện Cyberpunk/Retro tùy chỉnh.",
      "tech_stack": "Android (Kotlin / Webview PWA) + PC Server (Node.js / Rust / Go) + WebSockets",
      "risks": "Phụ thuộc vào kết nối mạng LAN/Firewall của Windows. Né bằng cách tích hợp tính năng tự động tìm kiếm IP (mDNS / UDP Broadcast) và hướng dẫn cấp quyền Firewall 1-click.",
      "score_total": 82,
      "score_pain": 17,
      "score_money": 15,
      "score_mvp": 16,
      "score_competition": 17,
      "score_clone": 17,
      "created_at": "2026-12-10T04:48:26Z",
      "updated_at": "2026-12-10T04:48:26Z",
      "source_signal_ids": [
        "b3e69c48084c40456739"
      ],
      "customer_quotes": [
        "Couldn’t find a second-screen dashboard we liked... Fully customizable dashboards, widgets, hardware and FPS monitoring, Spotify integration",
        "It’s free, open source, supports touchscreens... No account or telemetry."
      ],
      "mvp_features": [
        "Bảng theo dõi phần cứng PC (CPU %, RAM %, GPU Temp)",
        "Widget điều khiển nhạc Spotify (Play/Pause, Next, Artwork)",
        "Bàn phím tắt tùy chỉnh 6-12 nút (Mute Mic, Launch App, Macro phím)",
        "Chế độ bảo vệ màn hình AMOLED chống lưu ảnh (OLED Burn-in Protection)"
      ],
      "aso_seo_keywords": [
        "turn old android to pc monitor",
        "stream deck alternative free android",
        "pc hardware monitor remote app",
        "man hinh phu cho pc tu dien thoai cu"
      ]
    },
    {
      "id": "8648bd12e5ffb66ece",
      "title": "WebCheck 1-Touch — Kiểm Tra Nhanh 7 Lỗi SEO & HTML Trước Khi Export Site",
      "tagline": "WebApp & Chrome Extension kiểm tra tức thì 7 tiêu chuẩn HTML/SEO chí mạng trước khi publish website",
      "platform": "WebApp / PWA",
      "opportunity_type": "Pain Point Mới",
      "market": "Global (US)",
      "source_bot": "launch_wrapper_bot",
      "source_name": "Product Hunt Daily",
      "source_url": "https://www.producthunt.com/products/e-roe-website-check-up",
      "pain_summary": "Các Web Developer, Indie Hacker và Freelancer thường quên kiểm tra các thẻ Meta cơ bản, Alt text của ảnh, Open Graph image, hoặc liên kết vỡ trước khi bấm 'Publish'. Các tool audit SEO hiện tại như Ahrefs/Semrush quá cồng kềnh, đắt đỏ và chỉ quét sau khi trang web đã lên production.",
      "clone_strategy": "Tạo một Micro WebTool & Widget thả URL/HTML vào là kiểm tra ngay 7 chỉ số cốt lõi trong 2 giây: (1) Missing Meta Title/Description, (2) Missing Image Alt Text, (3) Open Graph Preview (Facebook/Twitter share), (4) Broken Internal Links, (5) Canonical Tag Check, (6) Heading H1 Structure, (7) Favicon & Viewport Status.",
      "monetization_model": "Miễn phí 100% bản WebApp để kéo traffic SEO. Bán Chrome Extension Pro $5 (One-time purchase trên Chrome Web Store) hỗ trợ tự động cảnh báo lỗi ngay khi bật localhost.",
      "tech_stack": "HTML5 / Vanilla JS / Node.js Cheerio (Web Scraper) + Chrome Extension Manifest V3",
      "risks": "Rào cản kỹ thuật thấp nên dễ bị clone; lợi thế cạnh tranh sẽ nằm ở tốc độ quét cực nhanh và UX đơn giản.",
      "score_total": 82,
      "score_pain": 15,
      "score_money": 14,
      "score_mvp": 20,
      "score_competition": 17,
      "score_clone": 16,
      "created_at": "2026-12-10T04:48:26Z",
      "updated_at": "2026-12-10T04:48:26Z",
      "source_signal_ids": [
        "e462ff531bc4c2791255"
      ],
      "customer_quotes": [
        "Seven HTML checks before you publish a webpage."
      ],
      "mvp_features": [
        "Dán URL hoặc mã HTML để quét tức thì 7 lỗi cơ bản",
        "Trình xem trước hiển thị thực tế khi share link lên Facebook/Twitter/LinkedIn",
        "Xuất báo cáo Checklist dưới dạng Markdown / PDF ngắn gọn",
        "Chrome Extension hỗ trợ bấm 1-click quét ngay trang đang dev (localhost supported)"
      ],
      "aso_seo_keywords": [
        "pre publish html checker",
        "quick seo audit tool",
        "open graph preview checker",
        "website launch checklist"
      ]
    },
    {
      "id": "8dd573c14d884d963b",
      "title": "StreamTube Native — Trình Xem Video Không Quảng Cáo & Chạy Nền",
      "tagline": "Xem video mượt mà, tích hợp SponsorBlock tự bỏ qua quảng cáo tài trợ và phát nhạc khi tắt màn hình",
      "platform": "Android App",
      "opportunity_type": "Wrapper / Tool SEO",
      "market": "Global (US)",
      "source_bot": "launch_wrapper_bot",
      "source_name": "GitHub Trending (Android fast-growing)",
      "source_url": "https://github.com/Avaneesh-Inamdar/Stream-Tube-Desktop",
      "pain_summary": "Người dùng Android liên tục tìm kiếm 'free android app without ads' và giải pháp thay thế YouTube Vanced đã sụp đổ. Dự án mã nguồn mở Stream-Tube trên GitHub đạt hơn 2.700 sao nhờ tích hợp sẵn SponsorBlock (bỏ qua đoạn QC tài trợ trong video) và DeArrow nhưng thiếu một bản Android APK công lập mượt mà dễ cài.",
      "clone_strategy": "Bọc (Wrapper) mã nguồn engine phát nhạc/video mã nguồn mở, dựng giao diện Android Native siêu nhẹ, không quảng cáo rác, không thu thập dữ liệu cá nhân.",
      "monetization_model": "Phát hành miễn phí 100% (Open-source / Privacy-first) để kéo traffic; Nhận Donate qua BuyMeACoffee/Patreon hoặc bán dịch vụ Backup Cloud Playlist riêng.",
      "tech_stack": "Kotlin + ExoPlayer + NewPipeExtractor API + SponsorBlock REST API",
      "risks": "Rủi ro chính sách Google Play Store về bản quyền video -> Cần phát hành dạng F-Droid / GitHub APK / APKPure hoặc làm ASO né từ khóa nhạy cảm.",
      "score_total": 82,
      "score_pain": 20,
      "score_money": 12,
      "score_mvp": 17,
      "score_competition": 15,
      "score_clone": 18,
      "created_at": "2026-12-10T04:42:18Z",
      "updated_at": "2026-12-10T04:42:18Z",
      "source_signal_ids": [
        "8fe65686157f3d1b2a88"
      ],
      "customer_quotes": [
        "free android music app without ads",
        "Native YouTube client with SponsorBlock, DeArrow and Return YouTube Dislike built in",
        "offline video downloader app for android"
      ],
      "mvp_features": [
        "Phát video YouTube không có quảng cáo đệm",
        "Tự động nhảy qua các đoạn sponsor, intro dài nhờ SponsorBlock API",
        "Hỗ trợ phát nhạc chạy nền khi tắt màn hình (Background Audio Playback)",
        "Tải nhạc MP3 / Video MP4 về máy nghe offline"
      ],
      "aso_seo_keywords": [
        "youtube client no ads android",
        "sponsorblock android player",
        "background video music player",
        "free video downloader offline"
      ]
    },
    {
      "id": "64e2d68fd56b14d312",
      "title": "ShieldOps — Kiểm Soát Quyền & Quyền Riêng Tư App Android",
      "tagline": "Theo dõi app nào đang lén đọc vị trí, camera, micro & theo dõi lưu lượng mạng real-time",
      "platform": "Android App",
      "opportunity_type": "Wrapper / Tool SEO",
      "market": "Global (US)",
      "source_bot": "launch_wrapper_bot",
      "source_name": "GitHub Trending (Android fast-growing)",
      "source_url": "https://github.com/ybblab/Jiumi",
      "pain_summary": "Người dùng Android ngày càng lo ngại bị các app nghe lén, theo dõi vị trí và chạy ngầm tốn dung lượng 4G. Dự án mã nguồn mở Jiumi đang rất hot trên GitHub (2.3k stars) chứng minh nhu cầu giám sát quyền ứng dụng không cần Root đang rất cao.",
      "clone_strategy": "Đóng gói (Wrapper) và cải tiến UX từ core mã nguồn mở Jiumi/AppOps. Xây dựng giao diện Jetpack Compose hiện đại, hiển thị bảng điểm an toàn (Privacy Score) cho từng app đang cài trên máy.",
      "monetization_model": "Freemium: Miễn phí quét & xem nhật ký 24h. Gói Pro $3.99/năm hoặc $6.99 mua đứt để bật cảnh báo Popup thời gian thực khi có app truy cập ngầm vị trí/micro.",
      "tech_stack": "Kotlin + Jetpack Compose + AppOpsManager API + UsageStats + NetworkStatsManager",
      "risks": "Một số tính năng kiểm soát quyền chuyên sâu yêu cầu người dùng bật ADB hoặc Shizuku nếu không có root.",
      "score_total": 80,
      "score_pain": 16,
      "score_money": 14,
      "score_mvp": 17,
      "score_competition": 17,
      "score_clone": 16,
      "created_at": "2026-12-10T04:42:18Z",
      "updated_at": "2026-12-10T04:42:18Z",
      "source_signal_ids": [
        "ae5307394d2fdf084d49"
      ],
      "customer_quotes": [
        "Mã nguồn mở Jiumi đạt 2327 stars trên GitHub cho thấy người dùng rất quan tâm tới Android app activity & privacy monitor no root",
        "Cần công cụ trực quan hóa ứng dụng nào đang truy cập ngầm micro, vị trí và gửi dữ liệu ra ngoài"
      ],
      "mvp_features": [
        "Dashboard chấm điểm mức độ nguy hiểm/xâm phạm của các app đã cài",
        "Nhật ký thời gian thực (Activity Log): App nào vừa dùng Camera, Location, Clipboard",
        "Thống kê dung lượng mạng Internet (WiFi/4G) gửi đi của từng ứng dụng ngầm",
        "Gợi ý 1-click thu hồi các quyền nhạy cảm thừa thãi qua AppOps/Settings"
      ],
      "aso_seo_keywords": [
        "android privacy monitor no root",
        "app permission manager clean",
        "detect spyware background access",
        "android app activity tracker"
      ]
    }
  ],
  "signals": [
    {
      "id": "3b8e46df47cb755109ce",
      "source_bot": "pain_hunter_bot",
      "source_name": "Reddit r/sideproject",
      "signal_type": "reddit_pain_request",
      "market": "US",
      "platform_hint": "Android",
      "title": "[r/sideproject] I was tired of app blockers treating adults like kids - so I built an app - Peephole",
      "summary": "Subreddit r/sideproject (1 pts, 0 bình luận). Tín hiệu khớp: tired of, built a, i built, blocker, android. Nội dung: Sorry for the AI generated promo video but I hope you guys get the essence of the whole thing.\n\nI built this android app with just one purpose in mind - the existing app blockers don't really help me. It has always been too much or too little friction, both makes you delete the app in the end. So I thought of gradually degrading the experience of the user in order to help them ease off the app instead of just a blocking wall or a small friction that becomes routine overtime. \n\nAlso I have used ads as a way to disincentivize people. And since people hate ads, it incentivizes the developer i.e. me and disincentivizes the user. \n\nHere is the google play link - [https://play.google.com/store/apps/details?id=com.dhirav.peephole](https://play.google.com/store/apps/details?id=com.dhirav.peephole)\n\nLet me know what you guys think and any form of feedback is appreciated.\n\nThanks for giving time to this post. Lots of Love.",
      "url": "https://www.reddit.com/r/SideProject/comments/1yh9utn/i_was_tired_of_app_blockers_treating_adults_like/",
      "engagement_score": 100.0,
      "collected_at": "2026-12-10T04:47:03Z",
      "analyzed": 1,
      "metadata": {
        "subreddit": "sideproject",
        "upvotes": 1,
        "comments": 0,
        "matched_signals": [
          "tired of",
          "built a",
          "i built",
          "blocker",
          "android"
        ]
      }
    },
    {
      "id": "0eca00152e25af1be2a8",
      "source_bot": "pain_hunter_bot",
      "source_name": "Reddit r/sideproject",
      "signal_type": "reddit_pain_request",
      "market": "US",
      "platform_hint": "Android",
      "title": "[r/sideproject] I built a free, 100% offline Android app that locks Instagram/Youtube until you solve JEE/NEET questions (no Google Lens or Split-Screen cheating)",
      "summary": "Subreddit r/sideproject (1 pts, 0 bình luận). Tín hiệu khớp: tired of, built a, i built, android. Nội dung: I got tired of mindlessly opening Instagram while studying, so I built an Android app locker called \\*\\*Redempt X\\*\\*. Whenever you try to open a locked app, you have to solve a set of JEE Mains, JEE Advanced, NEET (Phy/Chem/Bio), or Logical Reasoning questions first.\n\n\\*\\*What it does:\\*\\*\n\n\\- \\*\\*Real exam questions (100% offline):\\*\\* Works without internet, no login, no ads.\n\n\\- \\*\\*Mistake Review:\\*\\* If you get a question wrong, it shows your pick vs. the right answer at the end of the set before giving you a fresh set.\n\n\\- \\*\\*Anti-Cheat:\\*\\* Blocks screenshots, Google Lens / Circle to Search, Split Screen, and Pop-up View so you can't cheat your way through.\n\n\\- \\*\\*Cooldown Timer:\\*\\* Once unlocked, you get a configurable gap (default 10 mins) before it re-locks.\n\n\\*\\*Download & Security:\\*\\*\n\n\\- \\*\\*GitHub + APK Download:\\*\\* [https://github.com/Shoyeab266/Redempt-X/releases](https://github.com/Shoyeab266/Redempt-X/releases)\n\n\\- \\*\\*VirusTotal Scan:\\*\\* [https://www.virustotal.com/gui/file/8a25e3c948b049a84cd88b09373b1d8553a1383bd90b2b78d11e5cfb284d342e?nocache=1](https://www.virustotal.com/gui/file/8a25e3c948b049a84cd88b09373b1d8553a1383bd90b2b78d11e5cfb284d342e?nocache=",
      "url": "https://www.reddit.com/r/SideProject/comments/1yh9y4l/i_built_a_free_100_offline_android_app_that_locks/",
      "engagement_score": 97.4,
      "collected_at": "2026-12-10T04:47:03Z",
      "analyzed": 1,
      "metadata": {
        "subreddit": "sideproject",
        "upvotes": 1,
        "comments": 0,
        "matched_signals": [
          "tired of",
          "built a",
          "i built",
          "android"
        ]
      }
    },
    {
      "id": "8355bc6c931bb664ef7f",
      "source_bot": "pain_hunter_bot",
      "source_name": "Reddit r/somebodymakethis",
      "signal_type": "reddit_pain_request",
      "market": "US",
      "platform_hint": "Both",
      "title": "[r/somebodymakethis] What kind of app would you actually pay for?",
      "summary": "Subreddit r/somebodymakethis (1 pts, 0 bình luận). Tín hiệu khớp: willing to pay, one-time payment. Nội dung: Hey everyone!\n\nI'm curious about something. What's an app you wish existed, or an app that would genuinely make your life easier, that you'd actually be willing to pay for?\n\nI'm interested in all kinds of payment models:\n\n* A one-time payment (pay once, own it forever).\n* A monthly or yearly subscription.\n* Pay-per-use or paying for a specific service.\n\nIt doesn't have to be some crazy revolutionary idea. Even something simple that solves an annoying everyday problem.\n\nI'd love to hear your ideas, and more importantly, what would make you consider it worth paying for.\n\nThanks!",
      "url": "https://www.reddit.com/r/SomebodyMakeThis/comments/1yfzldr/what_kind_of_app_would_you_actually_pay_for/",
      "engagement_score": 92.4,
      "collected_at": "2026-12-10T04:47:03Z",
      "analyzed": 1,
      "metadata": {
        "subreddit": "somebodymakethis",
        "upvotes": 1,
        "comments": 0,
        "matched_signals": [
          "willing to pay",
          "one-time payment"
        ]
      }
    },
    {
      "id": "53fd5db8910bf18a298c",
      "source_bot": "store_clone_bot",
      "source_name": "Google Play VN Reviews",
      "signal_type": "play_review_pain",
      "market": "VN",
      "platform_hint": "Android",
      "title": "[Play VN 4.75★ | 5.000.000+] Quản lý Ngân sách Chi tiêu — quản lý chi tiêu cá nhân offline",
      "summary": "Ngách tìm kiếm (VN): 'quản lý chi tiêu cá nhân offline'. App: Quản lý Ngân sách Chi tiêu (com.blodhgard.easybudget) — Rating: 4.75★, Lượt tải: 5.000.000+. Từ khóa khách chửi nhiều nhất: thiếu, quảng cáo, ad, sign in. Trích review 1-2★ mới nhất: [1★] Thiếu tính năng thêm nợ cho khoản nợ hiện có, quá tệ | [1★] Mới tạo 3 cái, thêm mục thứ 4 là bắt nạp nâng cấp, chưa trải nghiệm đc gì, làm mất hứng | [1★] Tôi bỏ 14.000 won để mua bản cao cấp nhưng lại không thể xuất được file báo cáo thu chi ra bản in. Sau khi đăng nhập lại thì mọi dữ liệu đã biến mất dù tài khoản dùng gói pre | [1★] 👎👎👎do có chứa quảng cáo toàn màn hình nên dẹp qua 1 bên, còn giá thì quá cao. | [2★] Tôi trả bản pro 400k từ tháng 9/2024 cho 1 năm. Mà hn tôi xoá dữ liệu để bắt đầu 1 năm mới thì bị mất tk luôn. Fai đăng ký lại sao add? Tôi chỉ xoá dữ liệu tại sao lại xoá tk của tôi? Giờ fai mua lại sao? | [2★] i lost 50 vnd to improve to PRO with purpose to get Sign in and sign out to protect my information when some borrow my iphone and they can check. but after improve i still can not see the sign in and sign out request. re",
      "url": "https://play.google.com/store/apps/details?id=com.blodhgard.easybudget",
      "engagement_score": 90.0,
      "collected_at": "2026-12-10T04:47:03Z",
      "analyzed": 1,
      "metadata": {
        "app_id": "com.blodhgard.easybudget",
        "niche_query": "quản lý chi tiêu cá nhân offline",
        "rating": 4.75,
        "installs": "5.000.000+",
        "top_pain_terms": [
          "thiếu",
          "quảng cáo",
          "ad",
          "sign in"
        ],
        "sample_reviews": [
          "[1★] Thiếu tính năng thêm nợ cho khoản nợ hiện có, quá tệ",
          "[1★] Mới tạo 3 cái, thêm mục thứ 4 là bắt nạp nâng cấp, chưa trải nghiệm đc gì, làm mất hứng",
          "[1★] Tôi bỏ 14.000 won để mua bản cao cấp nhưng lại không thể xuất được file báo cáo thu chi ra bản in. Sau khi đăng nhập lại thì mọi dữ liệu đã biến mất dù tài khoản dùng gói pre",
          "[1★] 👎👎👎do có chứa quảng cáo toàn màn hình nên dẹp qua 1 bên, còn giá thì quá cao.",
          "[2★] Tôi trả bản pro 400k từ tháng 9/2024 cho 1 năm. Mà hn tôi xoá dữ liệu để bắt đầu 1 năm mới thì bị mất tk luôn. Fai đăng ký lại sao add? Tôi chỉ xoá dữ liệu tại sao lại xoá tk của tôi? Giờ fai mua lại sao?",
          "[2★] i lost 50 vnd to improve to PRO with purpose to get Sign in and sign out to protect my information when some borrow my iphone and they can check. but after improve i still can not see the sign in and sign out request. re"
        ]
      }
    },
    {
      "id": "18fa2c79af85ce11d967",
      "source_bot": "launch_wrapper_bot",
      "source_name": "Product Hunt Daily",
      "signal_type": "product_hunt_launch",
      "market": "US",
      "platform_hint": "Android + Web",
      "title": "[Product Hunt #1] StatsRaven",
      "summary": "Sản phẩm mới launch trên Product Hunt: StatsRaven. Mô tả: Self-hosted analytics you can talk to Discussion | Link. Đánh giá khả năng làm bản Android gọn nhẹ / offline hoặc bản Việt hóa.",
      "url": "https://www.producthunt.com/products/statsraven",
      "engagement_score": 84.5,
      "collected_at": "2026-12-10T04:47:03Z",
      "analyzed": 1,
      "metadata": {
        "rank": 1
      }
    },
    {
      "id": "8a70122fd494d3236613",
      "source_bot": "pain_hunter_bot",
      "source_name": "Reddit r/sideproject",
      "signal_type": "reddit_pain_request",
      "market": "US",
      "platform_hint": "Both",
      "title": "[r/sideproject] https//www.SkyeWriter.Tech We just launched!!",
      "summary": "Subreddit r/sideproject (1 pts, 0 bình luận). Tín hiệu khớp: no subscription. Nội dung: # From manuscript to printed book, in one program.\n\nSkyeWriter is a word processor for writers and self-publishers, on Windows and Linux. It lays out a Word document the way Word does, and makes the print file, the ebook and the accessible PDF from the same manuscript. It runs on your own computer: no account, no subscription, no telemetry.\n\n[https://skyewriter.tech/#savings](https://skyewriter.tech/#savings) See what our Launch pricing saves you!\n\nLaunch price: $49 through New Year’s Day, January 1, 2027. From January 2nd on a license is $99.",
      "url": "https://www.reddit.com/r/SideProject/comments/1yh9uja/httpswwwskyewritertech_we_just_launched/",
      "engagement_score": 76.4,
      "collected_at": "2026-12-10T04:47:03Z",
      "analyzed": 1,
      "metadata": {
        "subreddit": "sideproject",
        "upvotes": 1,
        "comments": 0,
        "matched_signals": [
          "no subscription"
        ]
      }
    },
    {
      "id": "b3e69c48084c40456739",
      "source_bot": "pain_hunter_bot",
      "source_name": "Reddit r/somebodymakethis",
      "signal_type": "reddit_pain_request",
      "market": "US",
      "platform_hint": "Both",
      "title": "[r/somebodymakethis] morty8170/EmberDeck: A free dashboard for the small screen next to your monitor, by touch or mouse: performance, music, audio, games and shortcuts for Windows, with optional Home Assistant, Discord and AI-agent integrations.",
      "summary": "Subreddit r/somebodymakethis (2 pts, 1 bình luận). Tín hiệu khớp: open source, i built, widget. Nội dung: **Couldn’t find a second-screen dashboard we liked, so I built my own – looking for testers!**\n\nMy girlfriend and I bought small secondary monitors for our PC setups but couldn’t find software we were really happy with. So I built **EmberDeck** and decided to release it for free on GitHub.\n\nSome of its features:\n\n\t●\tFully customizable dashboards, widgets, themes and templates  \n\t●\tHardware and FPS monitoring  \n\t●\tSpotify, Discord, Claude Code and Codex integration  \n\t●\tSteamGridDB artwork and game library  \n\t●\tHome Assistant integration  \n\t●\tOLED protection  \n\t●\tAutomatic updates via GitHub\n\nIt’s free, open source, supports touchscreens and runs on Windows 10/11. No account or telemetry.\n\nI’m looking for people willing to test it and share honest feedback, bug reports or feature ideas.\n\nWould love to hear what you think!",
      "url": "https://www.reddit.com/r/SomebodyMakeThis/comments/1ygvaiy/morty8170emberdeck_a_free_dashboard_for_the_small/",
      "engagement_score": 75.6,
      "collected_at": "2026-12-10T04:47:03Z",
      "analyzed": 1,
      "metadata": {
        "subreddit": "somebodymakethis",
        "upvotes": 2,
        "comments": 1,
        "matched_signals": [
          "open source",
          "i built",
          "widget"
        ]
      }
    },
    {
      "id": "05a95c86112ca370da35",
      "source_bot": "launch_wrapper_bot",
      "source_name": "Product Hunt Daily",
      "signal_type": "product_hunt_launch",
      "market": "US",
      "platform_hint": "Android + Web",
      "title": "[Product Hunt #7] Sphere",
      "summary": "Sản phẩm mới launch trên Product Hunt: Sphere. Mô tả: Fast calorie tracking, built on USDA data Discussion | Link. Đánh giá khả năng làm bản Android gọn nhẹ / offline hoặc bản Việt hóa.",
      "url": "https://www.producthunt.com/products/sphere-7",
      "engagement_score": 75.5,
      "collected_at": "2026-12-10T04:47:03Z",
      "analyzed": 1,
      "metadata": {
        "rank": 7
      }
    },
    {
      "id": "c36995695770cb8c0d23",
      "source_bot": "pain_hunter_bot",
      "source_name": "Reddit r/sideproject",
      "signal_type": "reddit_pain_request",
      "market": "US",
      "platform_hint": "Android + Web",
      "title": "[r/sideproject] I got tired of re-recording product videos after every release, so I built a Claude plugin that makes them from my running app",
      "summary": "Subreddit r/sideproject (1 pts, 0 bình luận). Tín hiệu khớp: tired of, built a, i built. Nội dung: I have two small products, and every time we make some changes to the product, I need to re-record the demo videos.\n\nHonestly, I didn't mind the re-recording, but each re-recording always required a full day of work. So I started having Claude Code do it, and spent a few weeks learning what it gets wrong.\n\nFew issues I found\n\n* It always starts with an empty demo account.\n* Captions position is a bit off because during demo the screen keeps moving and captions can't be in the same spot.\n* While recording the mobile version, it was using a mouse arrow.\n\nDemo Studio is what came out of that. It's a plugin for Claude Code and the Claude desktop app.\n\nHow it works:\n\n1. You ask for a video of a feature, in plain words.\n2. It opens your app in a browser on your computer, signed in as a demo user with made-up history.\n3. It checks each scene before using it. The subject has to be on screen, nothing broken, no real customer data.\n4. You approve the plan and the script. Then it adds voice, captions, and your brand, and renders desktop and phone sizes.\n\nAfter the next release, it records only the screens that changed and reuses the rest.\n\nWhere it stands: it has made the videos on my own pro",
      "url": "https://www.reddit.com/r/SideProject/comments/1yha7k1/i_got_tired_of_rerecording_product_videos_after/",
      "engagement_score": 74.4,
      "collected_at": "2026-12-10T04:47:03Z",
      "analyzed": 1,
      "metadata": {
        "subreddit": "sideproject",
        "upvotes": 1,
        "comments": 0,
        "matched_signals": [
          "tired of",
          "built a",
          "i built"
        ]
      }
    },
    {
      "id": "1080d0feac52e088c8eb",
      "source_bot": "pain_hunter_bot",
      "source_name": "Reddit r/somebodymakethis",
      "signal_type": "reddit_pain_request",
      "market": "US",
      "platform_hint": "Both",
      "title": "[r/somebodymakethis] Dating app idea: separate feeds for personality and looks. Would you use it?",
      "summary": "Subreddit r/somebodymakethis (0 pts, 0 bình luận). Tín hiệu khớp: tired of, app idea. Nội dung: Yeah I know, this is like the 50000th dating app idea. Just curious about your thoughts, and what you think is broken about online dating in general.\n\n\\----\n\nI'm pretty tired of current dating apps. Either it's all about looks, or it's fully anonymous and you finally connect with someone, then their looks turn out to be a dealbreaker.\n\nMy idea is an app with two separate tabs:\n\n1. **Anonymous feed.** People share text, voice or video confessions. There's a weekly topic (eg. \"childhood trauma\"), but you can post about anything. You scroll and like the stories that really move you.\n2. **Swipe tab.** Regular profile pics.\n\nThe two aren't linked. But if you liked enough of someone's anonymous posts and also swiped right on them, and they did the same for you, the app matches you. You still don't know which stories were theirs, you just know you already like how they think.\n\nI know this means fewer matches, but hopefully better ones, where both people are actually curious about each other and the chats are more interesting.\n\nYes, privacy is a concern. Matches would only drop in batches (like 5+ at once) so you can't tell who liked what. And only share what you'd be ok with a future part",
      "url": "https://www.reddit.com/r/SomebodyMakeThis/comments/1yffygw/dating_app_idea_separate_feeds_for_personality/",
      "engagement_score": 74.0,
      "collected_at": "2026-12-10T04:47:03Z",
      "analyzed": 1,
      "metadata": {
        "subreddit": "somebodymakethis",
        "upvotes": 0,
        "comments": 0,
        "matched_signals": [
          "tired of",
          "app idea"
        ]
      }
    },
    {
      "id": "e91139741b0d6d5f8711",
      "source_bot": "pain_hunter_bot",
      "source_name": "Reddit r/somebodymakethis",
      "signal_type": "reddit_pain_request",
      "market": "US",
      "platform_hint": "Both",
      "title": "[r/somebodymakethis] Would you actually use an AI that doesn’t believe you?",
      "summary": "Subreddit r/somebodymakethis (0 pts, 0 bình luận). Tín hiệu khớp: built a, tracker. Nội dung: I’ve been working on an app called Doubtsy for the past couple of months, and I’m at a point where I’d love to hear what people outside my own circle think.  \nBasically, I got a bit bored of how agreeable most AI chatbots are. No matter what you tell them, they’re almost always supportive.  \nSo I thought, what if an AI actually doubted you?  \nSay you tell it you’re going to wake up at 7 tomorrow or walk 10,000 steps. It can call you out, challenge you and make a bet with you. Your phone then verifies whether you actually did it.  \nIf you prove it wrong, it has to admit defeat. It also remembers your past conversations, broken promises and wins, so you gradually build a sort of rivalry with it.  \nI don’t really want it to be another habit tracker or productivity app. I want it to be something you’d open because it’s fun to interact with, with personal improvement almost being a side effect.  \nI’ve already built a working iOS version, but obviously, as the person building it, I’m a little biased.  \nWould you genuinely find something like this entertaining? Or would you use it for two days and forget about it?  \nWhat would make you want to come back?  \nNot trying to sell anything here",
      "url": "https://www.reddit.com/r/SomebodyMakeThis/comments/1yfd88n/would_you_actually_use_an_ai_that_doesnt_believe/",
      "engagement_score": 74.0,
      "collected_at": "2026-12-10T04:47:03Z",
      "analyzed": 1,
      "metadata": {
        "subreddit": "somebodymakethis",
        "upvotes": 0,
        "comments": 0,
        "matched_signals": [
          "built a",
          "tracker"
        ]
      }
    },
    {
      "id": "e462ff531bc4c2791255",
      "source_bot": "launch_wrapper_bot",
      "source_name": "Product Hunt Daily",
      "signal_type": "product_hunt_launch",
      "market": "US",
      "platform_hint": "Android + Web",
      "title": "[Product Hunt #8] E-ROE Website Check-up",
      "summary": "Sản phẩm mới launch trên Product Hunt: E-ROE Website Check-up. Mô tả: Seven HTML checks before you publish a webpage Discussion | Link. Đánh giá khả năng làm bản Android gọn nhẹ / offline hoặc bản Việt hóa.",
      "url": "https://www.producthunt.com/products/e-roe-website-check-up",
      "engagement_score": 74.0,
      "collected_at": "2026-12-10T04:47:03Z",
      "analyzed": 1,
      "metadata": {
        "rank": 8
      }
    },
    {
      "id": "30dfc6ec7387a1b71b0d",
      "source_bot": "launch_wrapper_bot",
      "source_name": "Product Hunt Daily",
      "signal_type": "product_hunt_launch",
      "market": "US",
      "platform_hint": "Android + Web",
      "title": "[Product Hunt #9] Amnify",
      "summary": "Sản phẩm mới launch trên Product Hunt: Amnify. Mô tả: AI agents that find security issues and fix them via PRs Discussion | Link. Đánh giá khả năng làm bản Android gọn nhẹ / offline hoặc bản Việt hóa.",
      "url": "https://www.producthunt.com/products/amnify",
      "engagement_score": 72.5,
      "collected_at": "2026-12-10T04:47:03Z",
      "analyzed": 1,
      "metadata": {
        "rank": 9
      }
    },
    {
      "id": "03ca1e1f5b41dbdf7392",
      "source_bot": "launch_wrapper_bot",
      "source_name": "Product Hunt Daily",
      "signal_type": "product_hunt_launch",
      "market": "US",
      "platform_hint": "Android + Web",
      "title": "[Product Hunt #10] ForeverLink",
      "summary": "Sản phẩm mới launch trên Product Hunt: ForeverLink. Mô tả: The MCP for your World of Warcraft character Discussion | Link. Đánh giá khả năng làm bản Android gọn nhẹ / offline hoặc bản Việt hóa.",
      "url": "https://www.producthunt.com/products/foreverlink",
      "engagement_score": 71.0,
      "collected_at": "2026-12-10T04:47:03Z",
      "analyzed": 1,
      "metadata": {
        "rank": 10
      }
    },
    {
      "id": "6028ff3e2b78340ac43b",
      "source_bot": "launch_wrapper_bot",
      "source_name": "GitHub Trending (Android fast-growing)",
      "signal_type": "github_wrapper_candidate",
      "market": "US",
      "platform_hint": "Android",
      "title": "[GitHub 15730★ | Rust] erkamyaman/rust-anything",
      "summary": "Repo mới tạo gần đây đạt 15730★ (Rust). Topics: agent-skills, claude-code, cli, code-migration, codex, ffi. Mô tả: Rewrite your app in Rust, piece by piece, checked against the original at every step. Works with TypeScript, JavaScript, Python, Go, Ruby, Java, C, PHP, C#, Kotlin, PowerShell and Swift.. Góc khai thác: Mã nguồn mở Android tăng sao nhanh → Tham khảo kiến trúc/Clone cải tiến UX lên Play Store.",
      "url": "https://github.com/erkamyaman/rust-anything",
      "engagement_score": 98.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "stars": 15731,
        "language": "Rust",
        "topics": [
          "agent-skills",
          "claude-code",
          "cli",
          "code-migration",
          "codex",
          "ffi",
          "golang",
          "java"
        ],
        "category": "Android fast-growing"
      }
    },
    {
      "id": "39f047ee513f9bfb51ef",
      "source_bot": "launch_wrapper_bot",
      "source_name": "GitHub Trending (Android fast-growing)",
      "signal_type": "github_wrapper_candidate",
      "market": "US",
      "platform_hint": "Android",
      "title": "[GitHub 4227★ | Python] pierridotite/mobile-agent-testers",
      "summary": "Repo mới tạo gần đây đạt 4227★ (Python). Topics: accessibility-testing, ai-agents, ai-testing, android, android-emulator, claude. Mô tả: AI testers that use your mobile app like real users. 20 Claude Code agents on 20 iOS and Android phones, in parallel, on GitHub Actions. They report broken flows, translation, layout and accessibility bugs.. Góc khai thác: Mã nguồn mở Android tăng sao nhanh → Tham khảo kiến trúc/Clone cải tiến UX lên Play Store.",
      "url": "https://github.com/pierridotite/mobile-agent-testers",
      "engagement_score": 98.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "stars": 4227,
        "language": "Python",
        "topics": [
          "accessibility-testing",
          "ai-agents",
          "ai-testing",
          "android",
          "android-emulator",
          "claude",
          "claude-code",
          "e2e-testing"
        ],
        "category": "Android fast-growing"
      }
    },
    {
      "id": "18cc737679adf0753d9c",
      "source_bot": "launch_wrapper_bot",
      "source_name": "GitHub Trending (Android fast-growing)",
      "signal_type": "github_wrapper_candidate",
      "market": "US",
      "platform_hint": "Android",
      "title": "[GitHub 3212★ | TypeScript] qianyiai/KuroCat",
      "summary": "Repo mới tạo gần đây đạt 3212★ (TypeScript). Topics: 3d, ai-companion, android, bongo-cat, bongocat, claude-code. Mô tả: KuroCat (唯一官网 kurocat.org) — Free open-source 3D/2D desktop typing cat & AI companion (Bongo Cat alternative · MCP · Win/Mac/Linux/Android). Góc khai thác: Mã nguồn mở Android tăng sao nhanh → Tham khảo kiến trúc/Clone cải tiến UX lên Play Store.",
      "url": "https://github.com/qianyiai/KuroCat",
      "engagement_score": 98.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "stars": 3212,
        "language": "TypeScript",
        "topics": [
          "3d",
          "ai-companion",
          "android",
          "bongo-cat",
          "bongocat",
          "claude-code",
          "codex",
          "cross-platform"
        ],
        "category": "Android fast-growing"
      }
    },
    {
      "id": "8fe65686157f3d1b2a88",
      "source_bot": "launch_wrapper_bot",
      "source_name": "GitHub Trending (Android fast-growing)",
      "signal_type": "github_wrapper_candidate",
      "market": "US",
      "platform_hint": "Android",
      "title": "[GitHub 2708★ | Rust] Avaneesh-Inamdar/Stream-Tube-Desktop",
      "summary": "Repo mới tạo gần đây đạt 2708★ (Rust). Topics: dearrow, desktop-app, gpui, mpv, rust, sponsorblock. Mô tả: Native YouTube client for Windows, Linux and Android, with SponsorBlock, DeArrow and Return YouTube Dislike built in. No ads, no tracking.. Góc khai thác: Mã nguồn mở Android tăng sao nhanh → Tham khảo kiến trúc/Clone cải tiến UX lên Play Store.",
      "url": "https://github.com/Avaneesh-Inamdar/Stream-Tube-Desktop",
      "engagement_score": 98.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "stars": 2708,
        "language": "Rust",
        "topics": [
          "dearrow",
          "desktop-app",
          "gpui",
          "mpv",
          "rust",
          "sponsorblock",
          "windows",
          "youtube"
        ],
        "category": "Android fast-growing"
      }
    },
    {
      "id": "ae5307394d2fdf084d49",
      "source_bot": "launch_wrapper_bot",
      "source_name": "GitHub Trending (Android fast-growing)",
      "signal_type": "github_wrapper_candidate",
      "market": "US",
      "platform_hint": "Android",
      "title": "[GitHub 2327★ | Kotlin] ybblab/Jiumi",
      "summary": "Repo mới tạo gần đây đạt 2327★ (Kotlin). Topics: android, android-app, app-management, app-monitoring, appops, kotlin. Mô tả: 揪咪 Jiumi：开源安卓应用行为监测与管理 App，查看权限访问和网络活动。Android app activity & privacy monitor. No root required.. Góc khai thác: Mã nguồn mở Android tăng sao nhanh → Tham khảo kiến trúc/Clone cải tiến UX lên Play Store.",
      "url": "https://github.com/ybblab/Jiumi",
      "engagement_score": 98.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "stars": 2327,
        "language": "Kotlin",
        "topics": [
          "android",
          "android-app",
          "app-management",
          "app-monitoring",
          "appops",
          "kotlin",
          "network-monitoring",
          "privacy"
        ],
        "category": "Android fast-growing"
      }
    },
    {
      "id": "d5f2449e9534e8bf2e61",
      "source_bot": "launch_wrapper_bot",
      "source_name": "GitHub Trending (Offline/Local-first tools)",
      "signal_type": "github_wrapper_candidate",
      "market": "US",
      "platform_hint": "Android + Web",
      "title": "[GitHub 9388★ | Python] microsoft/FreeHand",
      "summary": "Repo mới tạo gần đây đạt 9388★ (Python). Topics: agent-harness, agentopt, ai-agents, cli, coding-agent, llm-agents. Mô tả: The bitter lesson, applied to agent harnesses: preset workflows help weaker models but hold frontier ones back. Freehand keeps only one bash tool, a ~200-word prompt, a context the model manages itself, and a meter for context, cost and time, and leaves the rest to the model.. Góc khai thác: Tool CLI/Dev tăng sao nhanh → Cơ hội BỌC UI thành WebApp 1-chạm hoặc App Android cho người phổ thông.",
      "url": "https://github.com/microsoft/FreeHand",
      "engagement_score": 98.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "stars": 9390,
        "language": "Python",
        "topics": [
          "agent-harness",
          "agentopt",
          "ai-agents",
          "cli",
          "coding-agent",
          "llm-agents",
          "terminal-agent"
        ],
        "category": "Offline/Local-first tools"
      }
    },
    {
      "id": "9490b9565785c74486a7",
      "source_bot": "launch_wrapper_bot",
      "source_name": "GitHub Trending (Offline/Local-first tools)",
      "signal_type": "github_wrapper_candidate",
      "market": "US",
      "platform_hint": "Android + Web",
      "title": "[GitHub 7813★ | Python] Hut-hzf/ung220z-tool",
      "summary": "Repo mới tạo gần đây đạt 7813★ (Python). Topics: . Mô tả: ung220z-tool 是一个针对 UNG220Z，另含中兴/烽火/华为/九联多厂商适配、固件指纹识别与分家族排障建议的一键凭据提取工具，仅限在你自己的设备上用于找回忘记的管理密码、迁移宽带配置或安全自查。. Góc khai thác: Tool CLI/Dev tăng sao nhanh → Cơ hội BỌC UI thành WebApp 1-chạm hoặc App Android cho người phổ thông.",
      "url": "https://github.com/Hut-hzf/ung220z-tool",
      "engagement_score": 98.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "stars": 7815,
        "language": "Python",
        "topics": [],
        "category": "Offline/Local-first tools"
      }
    },
    {
      "id": "d56acdbbf328126a8bbf",
      "source_bot": "launch_wrapper_bot",
      "source_name": "GitHub Trending (Offline/Local-first tools)",
      "signal_type": "github_wrapper_candidate",
      "market": "US",
      "platform_hint": "Android + Web",
      "title": "[GitHub 3590★ | Rust] openai/mcpfs",
      "summary": "Repo mới tạo gần đây đạt 3590★ (Rust). Topics: . Mô tả: MCP Filesystem Tools. Góc khai thác: Tool CLI/Dev tăng sao nhanh → Cơ hội BỌC UI thành WebApp 1-chạm hoặc App Android cho người phổ thông.",
      "url": "https://github.com/openai/mcpfs",
      "engagement_score": 98.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "stars": 3590,
        "language": "Rust",
        "topics": [],
        "category": "Offline/Local-first tools"
      }
    },
    {
      "id": "16535034a0b445e816d0",
      "source_bot": "launch_wrapper_bot",
      "source_name": "GitHub Trending (Offline/Local-first tools)",
      "signal_type": "github_wrapper_candidate",
      "market": "US",
      "platform_hint": "Android + Web",
      "title": "[GitHub 2949★ | Rust] beautifulrem/tdl-next",
      "summary": "Repo mới tạo gần đây đạt 2949★ (Rust). Topics: cli, downloader, file-transfer, mtproto, ratatui, resumable-download. Mô tả: A fast, resumable Telegram downloader, uploader and exporter, written in Rust. Command-line tool and full-screen TUI.. Góc khai thác: Tool CLI/Dev tăng sao nhanh → Cơ hội BỌC UI thành WebApp 1-chạm hoặc App Android cho người phổ thông.",
      "url": "https://github.com/beautifulrem/tdl-next",
      "engagement_score": 98.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "stars": 2949,
        "language": "Rust",
        "topics": [
          "cli",
          "downloader",
          "file-transfer",
          "mtproto",
          "ratatui",
          "resumable-download",
          "rust",
          "tdl"
        ],
        "category": "Offline/Local-first tools"
      }
    },
    {
      "id": "e4e5863d96db823c3ef3",
      "source_bot": "launch_wrapper_bot",
      "source_name": "GitHub Trending (Offline/Local-first tools)",
      "signal_type": "github_wrapper_candidate",
      "market": "US",
      "platform_hint": "Android + Web",
      "title": "[GitHub 1160★ | Rust] EL4CTEO/rust-blender-mcp",
      "summary": "Repo mới tạo gần đây đạt 1160★ (Rust). Topics: 3d, 3d-modeling, ai-agents, blender, blender-addon, claude. Mô tả: Blender MCP, in Rust. 20x faster tool calls.. Góc khai thác: Tool CLI/Dev tăng sao nhanh → Cơ hội BỌC UI thành WebApp 1-chạm hoặc App Android cho người phổ thông.",
      "url": "https://github.com/EL4CTEO/rust-blender-mcp",
      "engagement_score": 98.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "stars": 1160,
        "language": "Rust",
        "topics": [
          "3d",
          "3d-modeling",
          "ai-agents",
          "blender",
          "blender-addon",
          "claude",
          "claude-code",
          "gamedev"
        ],
        "category": "Offline/Local-first tools"
      }
    },
    {
      "id": "31dd659c466b7bccbab0",
      "source_bot": "launch_wrapper_bot",
      "source_name": "GitHub Trending (CLI/Python wrapper candidates)",
      "signal_type": "github_wrapper_candidate",
      "market": "US",
      "platform_hint": "Android + Web",
      "title": "[GitHub 16162★ | Rust] wrong-nebula/sculta",
      "summary": "Repo mới tạo gần đây đạt 16162★ (Rust). Topics: 3d, 3mf, ai-agents, cad, gltf, mcp. Mô tả: A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent alternative to headless Blender: B-rep modeling, CLI, and MCP server. Góc khai thác: Tool CLI/Dev tăng sao nhanh → Cơ hội BỌC UI thành WebApp 1-chạm hoặc App Android cho người phổ thông.",
      "url": "https://github.com/wrong-nebula/sculta",
      "engagement_score": 98.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "stars": 16172,
        "language": "Rust",
        "topics": [
          "3d",
          "3mf",
          "ai-agents",
          "cad",
          "gltf",
          "mcp",
          "rust",
          "step"
        ],
        "category": "CLI/Python wrapper candidates"
      }
    },
    {
      "id": "fe54f4e55835eff9bc72",
      "source_bot": "launch_wrapper_bot",
      "source_name": "GitHub Trending (CLI/Python wrapper candidates)",
      "signal_type": "github_wrapper_candidate",
      "market": "US",
      "platform_hint": "Android + Web",
      "title": "[GitHub 5140★ | Python] gary23w/f-ck_data_brokers",
      "summary": "Repo mới tạo gần đây đạt 5140★ (Python). Topics: ccpa, cli, data-brokers, data-deletion, gdpr, lgpd. Mô tả: f*ck_data_brokers.py is a free, open-source Python script that sends opt-out and deletion requests to data brokers on your behalf.. Góc khai thác: Tool CLI/Dev tăng sao nhanh → Cơ hội BỌC UI thành WebApp 1-chạm hoặc App Android cho người phổ thông.",
      "url": "https://github.com/gary23w/f-ck_data_brokers",
      "engagement_score": 98.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "stars": 5140,
        "language": "Python",
        "topics": [
          "ccpa",
          "cli",
          "data-brokers",
          "data-deletion",
          "gdpr",
          "lgpd",
          "mcp",
          "mcp-server"
        ],
        "category": "CLI/Python wrapper candidates"
      }
    },
    {
      "id": "b0c4e64dc0b11b9dccd0",
      "source_bot": "launch_wrapper_bot",
      "source_name": "GitHub Trending (CLI/Python wrapper candidates)",
      "signal_type": "github_wrapper_candidate",
      "market": "US",
      "platform_hint": "Android + Web",
      "title": "[GitHub 5136★ | TypeScript] INK-Q/agy-fast",
      "summary": "Repo mới tạo gần đây đạt 5136★ (TypeScript). Topics: ai-agent, ai-coding, antigravity, antigravity-cli, antigravity-ide, antigravity-plugins. Mô tả: Non-invasive MCP accelerator plugin for Google Antigravity (CLI/Desktop/IDE): cuts LLM turns (-34%), token quota (-31%), and upload traffic (-40%) without affecting native UI or diffs.. Góc khai thác: Tool CLI/Dev tăng sao nhanh → Cơ hội BỌC UI thành WebApp 1-chạm hoặc App Android cho người phổ thông.",
      "url": "https://github.com/INK-Q/agy-fast",
      "engagement_score": 98.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "stars": 5137,
        "language": "TypeScript",
        "topics": [
          "ai-agent",
          "ai-coding",
          "antigravity",
          "antigravity-cli",
          "antigravity-ide",
          "antigravity-plugins",
          "coding-agent",
          "context-optimization"
        ],
        "category": "CLI/Python wrapper candidates"
      }
    },
    {
      "id": "fe115cfb94e37d127b13",
      "source_bot": "launch_wrapper_bot",
      "source_name": "GitHub Trending (WebApp Micro-SaaS/PWA)",
      "signal_type": "github_wrapper_candidate",
      "market": "US",
      "platform_hint": "WebApp",
      "title": "[GitHub 585★ | Swift] sidharthrajaram/walle",
      "summary": "Repo mới tạo gần đây đạt 585★ (Swift). Topics: claude-code, claude-skills, codex, codex-skill, coding-agents, skills. Mô tả: Cleans up after your coding agents like Claude Code and Codex. Entirely local utility, skill, and menu bar extension.. Góc khai thác: WebApp/PWA mã nguồn mở đang hot → Có thể triển khai SaaS hoặc đóng gói thành Android App.",
      "url": "https://github.com/sidharthrajaram/walle",
      "engagement_score": 98.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "stars": 585,
        "language": "Swift",
        "topics": [
          "claude-code",
          "claude-skills",
          "codex",
          "codex-skill",
          "coding-agents",
          "skills",
          "space-optimization",
          "storage"
        ],
        "category": "WebApp Micro-SaaS/PWA"
      }
    },
    {
      "id": "cb1a677264b984859e40",
      "source_bot": "store_clone_bot",
      "source_name": "App Store US (top-paid)",
      "signal_type": "ios_missing_on_android",
      "market": "US",
      "platform_hint": "iOS->Android Port",
      "title": "[iOS #2 US | Giá: $2.99] Shadowrocket — Utilities",
      "summary": "App iOS #2 bảng top-paid tại US: Shadowrocket | Giá: $2.99 (Dev: Shadow Launch Technology Limited). Thể loại: Utilities. KHÔNG THẤY BẢN ANDROID CHÍNH CHỦ trên Google Play US! (Đối thủ gần nhất: 安卓小火箭 - VPN Proxy Nodes). Cơ hội cực tốt để Port/Clone sang Android. Mô tả App Store: Rule based proxy utility client for iPhone/iPad.\n\n- Capture all HTTP/HTTPS/TCP traffic from any applications on your device, and redirect to the proxy server.\n- Record and display HTTP, HTTPS, DNS requests from your iOS devices.\n- Configure rules using domain match, domain suffix, domain keyword, CIDR IP range, and/or GeoIP lookup.\n- Measure traffic usage and network speed on WiFi, cellular, direct and proxy connections.\n- Import rule files from",
      "url": "https://apps.apple.com/us/app/shadowrocket/id932747118?uo=2",
      "engagement_score": 96.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "ios_rank": 2,
        "chart_type": "top-paid",
        "price": "$2.99",
        "artist": "Shadow Launch Technology Limited",
        "genres": [
          "Utilities"
        ],
        "play_check": {
          "status": "missing_on_android",
          "closest_android": "安卓小火箭 - VPN Proxy Nodes"
        }
      }
    },
    {
      "id": "af46ec0f3c89b7f45311",
      "source_bot": "store_clone_bot",
      "source_name": "App Store US (top-paid)",
      "signal_type": "ios_missing_on_android",
      "market": "US",
      "platform_hint": "iOS->Android Port",
      "title": "[iOS #9 US | Giá: $2.99] IvyPod — Music",
      "summary": "App iOS #9 bảng top-paid tại US: IvyPod | Giá: $2.99 (Dev: Jeremy Siegel). Thể loại: Music. KHÔNG THẤY BẢN ANDROID CHÍNH CHỦ trên Google Play US! (Đối thủ gần nhất: retroPod: ClickWheel Music App). Cơ hội cực tốt để Port/Clone sang Android. Mô tả App Store: Listen to your Apple Music collection through an interface inspired by the classic music players of the past - but with much, much more under the hood.  While IvyPod features advanced, fine-tuned lighting and haptics to create the illusion of actually holding a dedicated music player, it also contains features that would have never been possible in the past - without compromising simplicity and functionality.\n\nFeatures:\n- A wheel-based Apple Musi",
      "url": "https://apps.apple.com/us/app/ivypod/id6823045499?uo=2",
      "engagement_score": 96.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "ios_rank": 9,
        "chart_type": "top-paid",
        "price": "$2.99",
        "artist": "Jeremy Siegel",
        "genres": [
          "Music"
        ],
        "play_check": {
          "status": "missing_on_android",
          "closest_android": "retroPod: ClickWheel Music App"
        }
      }
    },
    {
      "id": "fa3f1f5d9d1dda22ffc8",
      "source_bot": "store_clone_bot",
      "source_name": "App Store US (top-paid)",
      "signal_type": "ios_missing_on_android",
      "market": "US",
      "platform_hint": "iOS->Android Port",
      "title": "[iOS #11 US | Giá: $5.99] Procreate Pocket — Graphics & Design",
      "summary": "App iOS #11 bảng top-paid tại US: Procreate Pocket | Giá: $5.99 (Dev: Savage Interactive Pty Ltd). Thể loại: Graphics & Design. KHÔNG THẤY BẢN ANDROID CHÍNH CHỦ trên Google Play US! (Đối thủ gần nhất: Infinite Painter). Cơ hội cực tốt để Port/Clone sang Android. Mô tả App Store: App of the Year winner Procreate Pocket is the most feature-packed and versatile art app ever designed for iPhone.\n\nProcreate Pocket has everything you need to create expressive sketches, gorgeous illustrations, design concepts, enhanced photos, and beautiful animations. Offering hundreds of handmade brushes, a suite of intuitive artistic tools, and an advanced layer system. Work on the couch, on the train, at the beach, or while waiting in line",
      "url": "https://apps.apple.com/us/app/procreate-pocket/id916366645?uo=2",
      "engagement_score": 96.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "ios_rank": 11,
        "chart_type": "top-paid",
        "price": "$5.99",
        "artist": "Savage Interactive Pty Ltd",
        "genres": [
          "Graphics & Design"
        ],
        "play_check": {
          "status": "missing_on_android",
          "closest_android": "Infinite Painter"
        }
      }
    },
    {
      "id": "335e32ab78e579f04c64",
      "source_bot": "store_clone_bot",
      "source_name": "App Store VN (top-paid)",
      "signal_type": "ios_missing_on_android",
      "market": "VN",
      "platform_hint": "iOS->Android Port",
      "title": "[iOS #6 VN | Giá: 799.000đ] AnkiMobile Flashcards — Education",
      "summary": "App iOS #6 bảng top-paid tại VN: AnkiMobile Flashcards | Giá: 799.000đ (Dev: Anki Software, LLC). Thể loại: Education. KHÔNG THẤY BẢN ANDROID CHÍNH CHỦ trên Google Play VN! (Đối thủ gần nhất: Thẻ thông minh AnkiDroid). Cơ hội cực tốt để Port/Clone sang Android. Mô tả App Store: Your decks, wherever you go! AnkiMobile is the official Anki app for iPhone and iPad, the flashcard app that more than 15 million learners worldwide have loved and trusted for over 20 years, made by the team behind Anki and AnkiWeb. Your purchase directly supports the open-source project that keeps Anki desktop free for everyone. Sync is included at no extra cost: no subscription, no sync fees. \n\nWhat you get:\n - Free sync with AnkiWeb. Keep your",
      "url": "https://apps.apple.com/vn/app/ankimobile-flashcards/id373493387?uo=2",
      "engagement_score": 96.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "ios_rank": 6,
        "chart_type": "top-paid",
        "price": "799.000đ",
        "artist": "Anki Software, LLC",
        "genres": [
          "Education"
        ],
        "play_check": {
          "status": "missing_on_android",
          "closest_android": "Thẻ thông minh AnkiDroid"
        }
      }
    },
    {
      "id": "d19300585550a69023c9",
      "source_bot": "pain_hunter_bot",
      "source_name": "Reddit r/saas",
      "signal_type": "reddit_pain_request",
      "market": "US",
      "platform_hint": "Android",
      "title": "[r/saas] Has anyone experienced a situation where users install the app but don't sign up?",
      "summary": "Subreddit r/saas (4 pts, 15 bình luận). Tín hiệu khớp: android. Nội dung: Hello, I’m a developer of a SaaS app that I launched just a few days ago.\n\n\n\nI recently launched the app and ran Android install ads through Google Ads. Between December 7th and 10th, Google Ads recorded 55 install conversions, but there have been almost no new sign-ups during that same period.\n\n\n\nHas anyone else had a similar experience? If so, how did you resolve it? In my app, users can browse shared pages without logging in, but a login is required for everything else. I offer login options via Google, Apple, and email.",
      "url": "https://www.reddit.com/r/SaaS/comments/1yh6wdj/has_anyone_experienced_a_situation_where_users/",
      "engagement_score": 94.6,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "subreddit": "saas",
        "upvotes": 4,
        "comments": 15,
        "matched_signals": [
          "android"
        ]
      }
    },
    {
      "id": "4ae150adc03d690fbcb2",
      "source_bot": "store_clone_bot",
      "source_name": "Google Play US Reviews",
      "signal_type": "play_review_pain",
      "market": "US",
      "platform_hint": "Android",
      "title": "[Play US 4.2★ | 500,000+] Mileage Tracker App by TripLog — mileage tracker expense log",
      "summary": "Ngách tìm kiếm (US): 'mileage tracker expense log'. App: Mileage Tracker App by TripLog (com.bizlog.triplog) — Rating: 4.2★, Lượt tải: 500,000+. Từ khóa khách chửi nhiều nhất: ad, permission, ads, wish, lag, used to be. Trích review 1-2★ mới nhất: [1★] payed for premium, made me get a free trial even after that and it's expired now. I've already reached out tried calling multiple times. is anyone going to reach out to me? | [1★] Doesn’t start automatically despite multiple settings adjustments and support calls. I wouldn't be so critical if not for my auto insurance app that recorded every single trip without fail when I was using it. | [1★] I WAS LIED TO. A FREE SERVICE IS NOT A PAID FOR SERVICE!!!!! False advertisement! | [1★] money making.FULL OF ADS.DONT DOWNLOAD.ADS EVERY 30 SECONDS. | [1★] worked fairly well, albeit a bit inaccurate, for about 6 weeks. then, stopped tracking my trips. checked permissions - all good. Uninstalled and reinstalled- still not working. I give up. I'll try something else. | [2★] wish they had EV options. shame.",
      "url": "https://play.google.com/store/apps/details?id=com.bizlog.triplog",
      "engagement_score": 92.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "app_id": "com.bizlog.triplog",
        "niche_query": "mileage tracker expense log",
        "rating": 4.2,
        "installs": "500,000+",
        "top_pain_terms": [
          "ad",
          "permission",
          "ads",
          "wish",
          "lag",
          "used to be"
        ],
        "sample_reviews": [
          "[1★] payed for premium, made me get a free trial even after that and it's expired now. I've already reached out tried calling multiple times. is anyone going to reach out to me?",
          "[1★] Doesn’t start automatically despite multiple settings adjustments and support calls. I wouldn't be so critical if not for my auto insurance app that recorded every single trip without fail when I was using it.",
          "[1★] I WAS LIED TO. A FREE SERVICE IS NOT A PAID FOR SERVICE!!!!! False advertisement!",
          "[1★] money making.FULL OF ADS.DONT DOWNLOAD.ADS EVERY 30 SECONDS.",
          "[1★] worked fairly well, albeit a bit inaccurate, for about 6 weeks. then, stopped tracking my trips. checked permissions - all good. Uninstalled and reinstalled- still not working. I give up. I'll try something else.",
          "[2★] wish they had EV options. shame."
        ]
      }
    },
    {
      "id": "5cf061a1c4d42266f2f6",
      "source_bot": "store_clone_bot",
      "source_name": "Google Play US Reviews",
      "signal_type": "play_review_pain",
      "market": "US",
      "platform_hint": "Android",
      "title": "[Play US 4.53★ | 1,000,000+] Mileage Tracker & Log - MileIQ — mileage tracker expense log",
      "summary": "Ngách tìm kiếm (US): 'mileage tracker expense log'. App: Mileage Tracker & Log - MileIQ (com.mobiledatalabs.mileiq) — Rating: 4.53★, Lượt tải: 1,000,000+. Từ khóa khách chửi nhiều nhất: price, subscription, ad, bug, need, ads. Trích review 1-2★ mới nhất: [1★] Scam. Avoid. They charge you for a year then block you from those records you paid for after the subscription is ended. | [1★] App won't open. Says it has a bug. | [1★] Update: Still great app but $139.99 per year? You have lost your mind! I will find another app. every penny as miles are tracked automatically and I can easily get professional reports. | [1★] Raising price by 87.5%?! zero chance I will renew with you. Your greed will be your downfall. | [1★] update: just got notified that 50$ price increase coming soon! absolutely rediculess! this is far! far! far! too aggressive. this app might work, but that doesnt mean im willing to pay 140$ a year for it. original review | [1★] logged me out of the app not sure when. now its tax season and we don't have the records. stay away. ps we have a pro subscription. won't load on web browser either",
      "url": "https://play.google.com/store/apps/details?id=com.mobiledatalabs.mileiq",
      "engagement_score": 92.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "app_id": "com.mobiledatalabs.mileiq",
        "niche_query": "mileage tracker expense log",
        "rating": 4.53,
        "installs": "1,000,000+",
        "top_pain_terms": [
          "price",
          "subscription",
          "ad",
          "bug",
          "need",
          "ads"
        ],
        "sample_reviews": [
          "[1★] Scam. Avoid. They charge you for a year then block you from those records you paid for after the subscription is ended.",
          "[1★] App won't open. Says it has a bug.",
          "[1★] Update: Still great app but $139.99 per year? You have lost your mind! I will find another app. every penny as miles are tracked automatically and I can easily get professional reports.",
          "[1★] Raising price by 87.5%?! zero chance I will renew with you. Your greed will be your downfall.",
          "[1★] update: just got notified that 50$ price increase coming soon! absolutely rediculess! this is far! far! far! too aggressive. this app might work, but that doesnt mean im willing to pay 140$ a year for it. original review",
          "[1★] logged me out of the app not sure when. now its tax season and we don't have the records. stay away. ps we have a pro subscription. won't load on web browser either"
        ]
      }
    },
    {
      "id": "c7fb9ab0b4b775b4b9b8",
      "source_bot": "store_clone_bot",
      "source_name": "Google Play US Reviews",
      "signal_type": "play_review_pain",
      "market": "US",
      "platform_hint": "Android",
      "title": "[Play US 4.57★ | 500,000,000+] CamScanner- scanner, PDF maker — offline pdf scanner no watermark",
      "summary": "Ngách tìm kiếm (US): 'offline pdf scanner no watermark'. App: CamScanner- scanner, PDF maker (com.intsig.camscanner) — Rating: 4.57★, Lượt tải: 500,000,000+. Từ khóa khách chửi nhiều nhất: ad, ads, pdf, subscription, watermark, paywall. Trích review 1-2★ mới nhất: [1★] I had rated this app a 5 star years ago. Today I would like to try the 3-day FREE premium (It was also advertised in bold letters \"NO PAYMENTS NOW\". Sure enough, as soon as I clicked continue, I was immediately debited $ | [1★] Too much ads, it can not let you do anything without showing you at least 10 ads | [1★] للاسف مع انه برنامج مشهور ومستخدمينه كثر الا انه اليوم طلعلي أكثر من مرة دعايات معروف عنها انها هكر... مثل تحديث برنامج ال PDF... | [1★] This app has the best auto-crop system but HORRIBLE AND NASTY with ads both on apple and android devices. The ads most of the time are unskippable and just ruin the whole \"quick scanning tool\" experience. Use the apps bu | [1★] Its so bad. Takes too long time to do any thing. | [1★] Avoid this scammer app – Extremely concerning subscription practices! This app gives users a free trial but makes cancellation unnecessarily difficult. Despite repeatedly requesting cancellation my requests were not acti",
      "url": "https://play.google.com/store/apps/details?id=com.intsig.camscanner",
      "engagement_score": 92.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "app_id": "com.intsig.camscanner",
        "niche_query": "offline pdf scanner no watermark",
        "rating": 4.57,
        "installs": "500,000,000+",
        "top_pain_terms": [
          "ad",
          "ads",
          "pdf",
          "subscription",
          "watermark",
          "paywall"
        ],
        "sample_reviews": [
          "[1★] I had rated this app a 5 star years ago. Today I would like to try the 3-day FREE premium (It was also advertised in bold letters \"NO PAYMENTS NOW\". Sure enough, as soon as I clicked continue, I was immediately debited $",
          "[1★] Too much ads, it can not let you do anything without showing you at least 10 ads",
          "[1★] للاسف مع انه برنامج مشهور ومستخدمينه كثر الا انه اليوم طلعلي أكثر من مرة دعايات معروف عنها انها هكر... مثل تحديث برنامج ال PDF...",
          "[1★] This app has the best auto-crop system but HORRIBLE AND NASTY with ads both on apple and android devices. The ads most of the time are unskippable and just ruin the whole \"quick scanning tool\" experience. Use the apps bu",
          "[1★] Its so bad. Takes too long time to do any thing.",
          "[1★] Avoid this scammer app – Extremely concerning subscription practices! This app gives users a free trial but makes cancellation unnecessarily difficult. Despite repeatedly requesting cancellation my requests were not acti"
        ]
      }
    },
    {
      "id": "da5aeecaacb7a9fe2bb7",
      "source_bot": "store_clone_bot",
      "source_name": "Google Play US Reviews",
      "signal_type": "play_review_pain",
      "market": "US",
      "platform_hint": "Android",
      "title": "[Play US 4.29★ | 50,000,000+] Forest: Stay Focused — app blocker focus timer",
      "summary": "Ngách tìm kiếm (US): 'app blocker focus timer'. App: Forest: Stay Focused (cc.forestapp) — Rating: 4.29★, Lượt tải: 50,000,000+. Từ khóa khách chửi nhiều nhất: ad, account, need, subscription, login, bug. Trích review 1-2★ mới nhất: [1★] This is a fraudulent app. It does not allow users to delete their accounts and steals their personal data. | [1★] ate my account. i paid for pro a long time ago and ive tried all of my emails, even though im 99% sure i know which one i used. (edit) i was able to login finally (my bad, a typo) but i no longer have pro, which was supp | [1★] worst productivity app. I am pro user. the app doesn't even allow to delete your previous records if needed. pathetic and disgusting app. | [1★] At first I loved the app, it made me wanna study just because id get to see another tree or flower grow or get to buy a new one to grow and it felt good. Unfortunately, after some time I started feeling like i was wastin | [1★] This app has just been getting worse. It used to be decent, just a cute timer. Now there's bugs and annoyances everywhere. Sometimes stop doesn't show, so you have to restarted the app. There's three slowly animated page | [1★] since yesterday it's not working I have tried multiple times but nothing seemed to be helping and I had to uninstall the app and lose my progress 😔 it's really frustrating and the app suddenly was Chinese after the lates",
      "url": "https://play.google.com/store/apps/details?id=cc.forestapp",
      "engagement_score": 92.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "app_id": "cc.forestapp",
        "niche_query": "app blocker focus timer",
        "rating": 4.29,
        "installs": "50,000,000+",
        "top_pain_terms": [
          "ad",
          "account",
          "need",
          "subscription",
          "login",
          "bug"
        ],
        "sample_reviews": [
          "[1★] This is a fraudulent app. It does not allow users to delete their accounts and steals their personal data.",
          "[1★] ate my account. i paid for pro a long time ago and ive tried all of my emails, even though im 99% sure i know which one i used. (edit) i was able to login finally (my bad, a typo) but i no longer have pro, which was supp",
          "[1★] worst productivity app. I am pro user. the app doesn't even allow to delete your previous records if needed. pathetic and disgusting app.",
          "[1★] At first I loved the app, it made me wanna study just because id get to see another tree or flower grow or get to buy a new one to grow and it felt good. Unfortunately, after some time I started feeling like i was wastin",
          "[1★] This app has just been getting worse. It used to be decent, just a cute timer. Now there's bugs and annoyances everywhere. Sometimes stop doesn't show, so you have to restarted the app. There's three slowly animated page",
          "[1★] since yesterday it's not working I have tried multiple times but nothing seemed to be helping and I had to uninstall the app and lose my progress 😔 it's really frustrating and the app suddenly was Chinese after the lates"
        ]
      }
    },
    {
      "id": "e5d8ce4716da3d77adb4",
      "source_bot": "store_clone_bot",
      "source_name": "Google Play US Reviews",
      "signal_type": "play_review_pain",
      "market": "US",
      "platform_hint": "Android",
      "title": "[Play US 4.48★ | 5,000,000+] Stay Focused: Site/App Blocker — app blocker focus timer",
      "summary": "Ngách tìm kiếm (US): 'app blocker focus timer'. App: Stay Focused: Site/App Blocker (com.stayfocused) — Rating: 4.48★, Lượt tải: 5,000,000+. Từ khóa khách chửi nhiều nhất: ad, subscription, need, limit, permission, greedy. Trích review 1-2★ mới nhất: [1★] SPYWARE Invasive Data Harvesting | [1★] bina paiso ke kam hi nhi Krna | [1★] I hated this, I didn't even do anything I downloaded it and now it was stuck in almost an hour of being locked, never downloading unless you actually need it, it didn't let me do anything! this app sucks! | [1★] no any improvement... no any action... it's to much silent app | [1★] paid premium but expected to pay again. I paid years ago and I'm expected to pay so much more to access what I already paid for. uninstalled and searching for another app. | [2★] This app is functional until there's an upgrade they want you to buy, then it becomes obnoxious. It's like it took back all the time I saved this year trying to tell it \"No thank you.\" I'm out.",
      "url": "https://play.google.com/store/apps/details?id=com.stayfocused",
      "engagement_score": 92.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "app_id": "com.stayfocused",
        "niche_query": "app blocker focus timer",
        "rating": 4.48,
        "installs": "5,000,000+",
        "top_pain_terms": [
          "ad",
          "subscription",
          "need",
          "limit",
          "permission",
          "greedy"
        ],
        "sample_reviews": [
          "[1★] SPYWARE Invasive Data Harvesting",
          "[1★] bina paiso ke kam hi nhi Krna",
          "[1★] I hated this, I didn't even do anything I downloaded it and now it was stuck in almost an hour of being locked, never downloading unless you actually need it, it didn't let me do anything! this app sucks!",
          "[1★] no any improvement... no any action... it's to much silent app",
          "[1★] paid premium but expected to pay again. I paid years ago and I'm expected to pay so much more to access what I already paid for. uninstalled and searching for another app.",
          "[2★] This app is functional until there's an upgrade they want you to buy, then it becomes obnoxious. It's like it took back all the time I saved this year trying to tell it \"No thank you.\" I'm out."
        ]
      }
    },
    {
      "id": "f49f4b4d1ba9f7986dd2",
      "source_bot": "store_clone_bot",
      "source_name": "Google Play US Reviews",
      "signal_type": "play_review_pain",
      "market": "US",
      "platform_hint": "Android",
      "title": "[Play US 4.69★ | 100,000,000+] Easy Voice Recorder — voice recorder transcribe offline",
      "summary": "Ngách tìm kiếm (US): 'voice recorder transcribe offline'. App: Easy Voice Recorder (com.coffeebeanventures.easyvoicerecorder) — Rating: 4.69★, Lượt tải: 100,000,000+. Từ khóa khách chửi nhiều nhất: ad, ads, need, permission, crash, freeze. Trích review 1-2★ mới nhất: [1★] change that I am not a fan | [1★] 🚫🚫🚫DO NOT LOAD THIS APP! Constantly runs ads while doing anything. It ignores the options u set where I have \"No permissions allowed\" while app is off, have it forced quit & it still manages to run ads while app is not u | [1★] Having to navigate and ad just when i want to start recording my doctor is incredibly inconvenient. Put it AFTER I STOP!!! | [1★] seems to never stop recording, turns itself on and restarted recording after I intentionally stopped and cleared it. like nothing I've ever used before. | [1★] changed ads structure and the ads are relentless. sad. | [1★] are you kidding me everything is deleted 💔 I needed those for court . DO NOT DOWNLOAD THIS APP",
      "url": "https://play.google.com/store/apps/details?id=com.coffeebeanventures.easyvoicerecorder",
      "engagement_score": 92.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "app_id": "com.coffeebeanventures.easyvoicerecorder",
        "niche_query": "voice recorder transcribe offline",
        "rating": 4.69,
        "installs": "100,000,000+",
        "top_pain_terms": [
          "ad",
          "ads",
          "need",
          "permission",
          "crash",
          "freeze"
        ],
        "sample_reviews": [
          "[1★] change that I am not a fan",
          "[1★] 🚫🚫🚫DO NOT LOAD THIS APP! Constantly runs ads while doing anything. It ignores the options u set where I have \"No permissions allowed\" while app is off, have it forced quit & it still manages to run ads while app is not u",
          "[1★] Having to navigate and ad just when i want to start recording my doctor is incredibly inconvenient. Put it AFTER I STOP!!!",
          "[1★] seems to never stop recording, turns itself on and restarted recording after I intentionally stopped and cleared it. like nothing I've ever used before.",
          "[1★] changed ads structure and the ads are relentless. sad.",
          "[1★] are you kidding me everything is deleted 💔 I needed those for court . DO NOT DOWNLOAD THIS APP"
        ]
      }
    },
    {
      "id": "f5c7c49bf020a7921102",
      "source_bot": "launch_wrapper_bot",
      "source_name": "GitHub Trending (WebApp Micro-SaaS/PWA)",
      "signal_type": "github_wrapper_candidate",
      "market": "US",
      "platform_hint": "Android",
      "title": "[GitHub 353★ | HTML] trycarlos/carlos",
      "summary": "Repo mới tạo gần đây đạt 353★ (HTML). Topics: agent-skills, ai-assisted, android, android-alternative, carlos, claude-code. Mô tả: A web-first mobile OS built on Linux, where websites and PWAs feel like native apps: it is like ChromeOS for phones.. Góc khai thác: Mã nguồn mở Android tăng sao nhanh → Tham khảo kiến trúc/Clone cải tiến UX lên Play Store.",
      "url": "https://github.com/trycarlos/carlos",
      "engagement_score": 90.2,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "stars": 353,
        "language": "HTML",
        "topics": [
          "agent-skills",
          "ai-assisted",
          "android",
          "android-alternative",
          "carlos",
          "claude-code",
          "degoogle",
          "linux-phone"
        ],
        "category": "WebApp Micro-SaaS/PWA"
      }
    },
    {
      "id": "fbe18fa35bb2763e5bf3",
      "source_bot": "store_clone_bot",
      "source_name": "Google Play VN Reviews",
      "signal_type": "play_review_pain",
      "market": "VN",
      "platform_hint": "Android",
      "title": "[Play VN 4.73★ | 5.000.000+] Money Lover: Quản lý chi tiêu — quản lý chi tiêu cá nhân offline",
      "summary": "Ngách tìm kiếm (VN): 'quản lý chi tiêu cá nhân offline'. App: Money Lover: Quản lý chi tiêu (com.bookmark.money) — Rating: 4.73★, Lượt tải: 5.000.000+. Từ khóa khách chửi nhiều nhất: lỗi, lag, chậm, mất dữ liệu. Trích review 1-2★ mới nhất: [1★] Quá mắc. Cố tình không giảm 80%. | [1★] Nếu mọi người xác định nộp tiền thì sử dụng ứng dụng còn ko thì nó sẽ khóa và những chi tiết chi tiêu các bạn đã sử dụng và ko xem lại được. | [1★] lỡ ấn mua cái trọn đời không nhưng không hoạt động yêu cầu hoàn tiền | [1★] update kiểu gì lỗi tùm lum, loạn hết xả lên dư 148 triệu. mỗi ví chi tiêu riêng bây giờ thành ra nó tự copy giao dịch ở những ví khác ra cho nhau lẫn lộn các chi tiêu mấy năm trước hết cả lên, làm dư 148 triệu. điều chỉn | [1★] APP RẤT TỆ, ĐỪNG CÓ DÙNG Lần đầu tiên thấy một cái app quản lý chi tiêu tệ như này, bản free thì gần như không dùng được, lock hầu hết mọi thứ qua bản premium. Nâng lên premium thì nhập số tiền ở ví cũng lag??? Liên kết  | [1★] Bản cập nhật mới bị lỗi, đã báo lỗi và được thông báo tiếp nhận nhưng 1 tuần rồi vẫn chưa sửa được lỗi.",
      "url": "https://play.google.com/store/apps/details?id=com.bookmark.money",
      "engagement_score": 90.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "app_id": "com.bookmark.money",
        "niche_query": "quản lý chi tiêu cá nhân offline",
        "rating": 4.73,
        "installs": "5.000.000+",
        "top_pain_terms": [
          "lỗi",
          "lag",
          "chậm",
          "mất dữ liệu"
        ],
        "sample_reviews": [
          "[1★] Quá mắc. Cố tình không giảm 80%.",
          "[1★] Nếu mọi người xác định nộp tiền thì sử dụng ứng dụng còn ko thì nó sẽ khóa và những chi tiết chi tiêu các bạn đã sử dụng và ko xem lại được.",
          "[1★] lỡ ấn mua cái trọn đời không nhưng không hoạt động yêu cầu hoàn tiền",
          "[1★] update kiểu gì lỗi tùm lum, loạn hết xả lên dư 148 triệu. mỗi ví chi tiêu riêng bây giờ thành ra nó tự copy giao dịch ở những ví khác ra cho nhau lẫn lộn các chi tiêu mấy năm trước hết cả lên, làm dư 148 triệu. điều chỉn",
          "[1★] APP RẤT TỆ, ĐỪNG CÓ DÙNG Lần đầu tiên thấy một cái app quản lý chi tiêu tệ như này, bản free thì gần như không dùng được, lock hầu hết mọi thứ qua bản premium. Nâng lên premium thì nhập số tiền ở ví cũng lag??? Liên kết ",
          "[1★] Bản cập nhật mới bị lỗi, đã báo lỗi và được thông báo tiếp nhận nhưng 1 tuần rồi vẫn chưa sửa được lỗi."
        ]
      }
    },
    {
      "id": "dd199a1bf237cca35926",
      "source_bot": "store_clone_bot",
      "source_name": "Google Play VN Reviews",
      "signal_type": "play_review_pain",
      "market": "VN",
      "platform_hint": "Android",
      "title": "[Play VN 4.24★ | 100.000+] Tanca - Chấm công, tính lương — chấm công tính lương tăng ca",
      "summary": "Ngách tìm kiếm (VN): 'chấm công tính lương tăng ca'. App: Tanca - Chấm công, tính lương (vn.greenapp.worktrack) — Rating: 4.24★, Lượt tải: 100.000+. Từ khóa khách chửi nhiều nhất: lỗi, chậm, ad, lag. Trích review 1-2★ mới nhất: [1★] trải nghiệm app chậm và không có gì gọi là AI | [1★] vô làm OT nhưng bấm vào ngày giờ thì không hiển thị được ngày giờ để chọn | [1★] cập nhật xong check in bị lỗi còn thao tác that đổi giờ không hiện luôn. tuyệt vời. yêu cầu hỗ trợ người dùng đi ạ | [1★] app éo có quên mật khẩu, có đổi mk bằng otp thì không hỗ trợ | [1★] Load cực lâu cực chậm, có mỗi việc chấm công thôi cũng đợi load đến 5-10p dù 5g/wifi bình thường | [1★] app lag vl, t toàn đến sớm mà phải chấm công muộn vì app lag",
      "url": "https://play.google.com/store/apps/details?id=vn.greenapp.worktrack",
      "engagement_score": 90.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "app_id": "vn.greenapp.worktrack",
        "niche_query": "chấm công tính lương tăng ca",
        "rating": 4.24,
        "installs": "100.000+",
        "top_pain_terms": [
          "lỗi",
          "chậm",
          "ad",
          "lag"
        ],
        "sample_reviews": [
          "[1★] trải nghiệm app chậm và không có gì gọi là AI",
          "[1★] vô làm OT nhưng bấm vào ngày giờ thì không hiển thị được ngày giờ để chọn",
          "[1★] cập nhật xong check in bị lỗi còn thao tác that đổi giờ không hiện luôn. tuyệt vời. yêu cầu hỗ trợ người dùng đi ạ",
          "[1★] app éo có quên mật khẩu, có đổi mk bằng otp thì không hỗ trợ",
          "[1★] Load cực lâu cực chậm, có mỗi việc chấm công thôi cũng đợi load đến 5-10p dù 5g/wifi bình thường",
          "[1★] app lag vl, t toàn đến sớm mà phải chấm công muộn vì app lag"
        ]
      }
    },
    {
      "id": "7e3bb4457e9185480684",
      "source_bot": "store_clone_bot",
      "source_name": "App Store US (top-paid)",
      "signal_type": "ios_weak_android_port",
      "market": "US",
      "platform_hint": "iOS->Android Port",
      "title": "[iOS #4 US | Giá: $2.99] HotSchedules — Business",
      "summary": "App iOS #4 bảng top-paid tại US: HotSchedules | Giá: $2.99 (Dev: HotSchedules). Thể loại: Business. Đã có bản Android (HotSchedules) nhưng rating thấp (3.59★, 1,000,000+) → Cơ hội làm bản Android mượt hơn. Mô tả App Store: HotSchedules is the industry's leading employee scheduling app because it’s the fastest and easiest way to manage your schedule and communicate with your team.  \n\nTeam members love it because they can swap, pick-up or release shifts with one click. Work-life balance is easily managed with automatic shift pick ups when you want more hours, and time off requests for when you don’t.  Calendar sync and notifications keep your Schedules and the roster",
      "url": "https://apps.apple.com/us/app/hotschedules/id294934058?uo=2",
      "engagement_score": 89.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "ios_rank": 4,
        "chart_type": "top-paid",
        "price": "$2.99",
        "artist": "HotSchedules",
        "genres": [
          "Business"
        ],
        "play_check": {
          "status": "exists",
          "android_title": "HotSchedules",
          "android_id": "com.tdr3.hs.android",
          "android_score": 3.59,
          "android_installs": "1,000,000+"
        }
      }
    },
    {
      "id": "5bf0d39b3bb59c6e6963",
      "source_bot": "store_clone_bot",
      "source_name": "App Store VN (top-free)",
      "signal_type": "ios_weak_android_port",
      "market": "VN",
      "platform_hint": "iOS->Android Port",
      "title": "[iOS #2 VN | Giá: Get] Viettel Tammi — Business",
      "summary": "App iOS #2 bảng top-free tại VN: Viettel Tammi | Giá: Get (Dev: Viettel Telecom). Thể loại: Business. Đã có bản Android (Viettel Tammi) nhưng rating thấp (3.12★, 10.000.000+) → Cơ hội làm bản Android mượt hơn. Mô tả App Store: Chào mừng bạn đến với Tammi – người bạn đồng hành số giúp cuộc sống của bạn và gia đình trở nên nhẹ nhàng, hài hòa hơn. Chỉ với một ứng dụng, bạn có thể trải nghiệm đầy đủ những nhu cầu, tiện ích dịch vụ thiết yếu của đời sống. Chúng tôi tin rằng công nghệ chỉ thực sự có ý nghĩa khi giúp bạn tiết kiệm thời gian cho những việc quan trọng nhất. \nTammi được thiết kế với giao diện tinh giản, dễ sử dụng cho mọi thành viên trong nhà: \n• Viễn thông thôn",
      "url": "https://apps.apple.com/vn/app/viettel-tammi/id6749427319?uo=2",
      "engagement_score": 89.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "ios_rank": 2,
        "chart_type": "top-free",
        "price": "Get",
        "artist": "Viettel Telecom",
        "genres": [
          "Business"
        ],
        "play_check": {
          "status": "exists",
          "android_title": "Viettel Tammi",
          "android_id": "com.viettel.appviettel",
          "android_score": 3.12,
          "android_installs": "10.000.000+"
        }
      }
    },
    {
      "id": "8a405ae2e30ef2e8e269",
      "source_bot": "store_clone_bot",
      "source_name": "App Store VN (top-free)",
      "signal_type": "ios_weak_android_port",
      "market": "VN",
      "platform_hint": "iOS->Android Port",
      "title": "[iOS #5 VN | Giá: Get] VNeTraffic — Lifestyle",
      "summary": "App iOS #5 bảng top-free tại VN: VNeTraffic | Giá: Get (Dev: GLOBAL TECHNOLOGY - TELECOMMUNICATIONS CORPORATION). Thể loại: Lifestyle. Đã có bản Android (VNeTraffic) nhưng rating thấp (4.08★, 5.000.000+) → Cơ hội làm bản Android mượt hơn. Mô tả App Store: VNeTraffic - Ứng dụng giao thông thông minh Việt Nam\nCác chức năng chính:\n\no Ứng dụng VNeTraffic thuộc bản quyền của Cục Cảnh sát giao thông – Bộ Công an ủy quyền cho Tổng công ty Công nghệ - Viễn thông Toàn Cầu là doanh nghiệp trực tiếp phục vụ Quốc phòng, an ninh theo Quyết định số 1609/QĐ-TTg của Thủ Tướng Chính phủ được phép đăng tải các ứng dụng lên kho AppStore theo giấy ủy quyền Số: 0901/HĐUQ.\n\no Ứng dụng VNeTraffic do Cục Cảnh sát giao th",
      "url": "https://apps.apple.com/vn/app/vnetraffic/id6475181815?uo=2",
      "engagement_score": 89.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "ios_rank": 5,
        "chart_type": "top-free",
        "price": "Get",
        "artist": "GLOBAL TECHNOLOGY - TELECOMMUNICATIONS CORPORATION",
        "genres": [
          "Lifestyle"
        ],
        "play_check": {
          "status": "exists",
          "android_title": "VNeTraffic",
          "android_id": "com.ots.c08.vnetraffic",
          "android_score": 4.08,
          "android_installs": "5.000.000+"
        }
      }
    },
    {
      "id": "c3cebf2b774f6d79467b",
      "source_bot": "store_clone_bot",
      "source_name": "App Store VN (top-free)",
      "signal_type": "ios_missing_on_android",
      "market": "VN",
      "platform_hint": "iOS->Android Port",
      "title": "[iOS #4 VN | Giá: Get] ForumFlash — Education",
      "summary": "App iOS #4 bảng top-free tại VN: ForumFlash | Giá: Get (Dev: Huy Nguyen). Thể loại: Education. KHÔNG THẤY BẢN ANDROID CHÍNH CHỦ trên Google Play VN! (Đối thủ gần nhất: EDUCATION FORUM). Cơ hội cực tốt để Port/Clone sang Android. Mô tả App Store: ForumFlash giúp bạn xây dựng thói quen học tiếng Anh qua những buổi học ngắn, rõ ràng và sinh động cùng Mochi.\n\nHỌC TỪNG CHÚT, NHỚ LÂU HƠN\n• Học từ vựng với flashcard, nghĩa, phiên âm và ví dụ.\n• Luyện tập theo bài và theo dõi các bước tiến trên bản đồ học tập.\n• Ôn lại thẻ, chọn mức độ ghi nhớ và quay lại những từ cần luyện thêm.\n• Khám phá các bài ngữ pháp với phần giải thích và luyện tập.\n\nGIỮ NHỊP HỌC CỦA RIÊNG BẠN\n• Theo dõi tiến độ, lịch sử",
      "url": "https://apps.apple.com/vn/app/forumflash/id6842394852?uo=2",
      "engagement_score": 86.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "ios_rank": 4,
        "chart_type": "top-free",
        "price": "Get",
        "artist": "Huy Nguyen",
        "genres": [
          "Education"
        ],
        "play_check": {
          "status": "missing_on_android",
          "closest_android": "EDUCATION FORUM"
        }
      }
    },
    {
      "id": "e7505ab2651594c5783b",
      "source_bot": "store_clone_bot",
      "source_name": "Google Play VN Reviews",
      "signal_type": "play_review_pain",
      "market": "VN",
      "platform_hint": "Android",
      "title": "[Play VN 4.8★ | 500.000+] Quản lý Tiền:Hóa đơn&Ngân sách — quản lý chi tiêu cá nhân offline",
      "summary": "Ngách tìm kiếm (VN): 'quản lý chi tiêu cá nhân offline'. App: Quản lý Tiền:Hóa đơn&Ngân sách (com.happy.money_manager) — Rating: 4.8★, Lượt tải: 500.000+. Từ khóa khách chửi nhiều nhất: thiếu, lỗi. Trích review 1-2★ mới nhất: [1★] thiếu mất mục chi tiêu hiển thị theo ngày, không xem dc ngày hôm qua hôm nay, chỉ xem đc tuần trước tuần này và tháng trước thnsg này, quá thiếu xót | [1★] lấy tiền thì nhanh lắm, khôi phục mua hàng thì lỗi | [1★] ANNALEEJ. RẤT TỆ. TỆ KINH KHỦNG KIẾP",
      "url": "https://play.google.com/store/apps/details?id=com.happy.money_manager",
      "engagement_score": 86.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "app_id": "com.happy.money_manager",
        "niche_query": "quản lý chi tiêu cá nhân offline",
        "rating": 4.8,
        "installs": "500.000+",
        "top_pain_terms": [
          "thiếu",
          "lỗi"
        ],
        "sample_reviews": [
          "[1★] thiếu mất mục chi tiêu hiển thị theo ngày, không xem dc ngày hôm qua hôm nay, chỉ xem đc tuần trước tuần này và tháng trước thnsg này, quá thiếu xót",
          "[1★] lấy tiền thì nhanh lắm, khôi phục mua hàng thì lỗi",
          "[1★] ANNALEEJ. RẤT TỆ. TỆ KINH KHỦNG KIẾP"
        ]
      }
    },
    {
      "id": "22810ba7af8e535c3525",
      "source_bot": "pain_hunter_bot",
      "source_name": "Reddit r/selfhosted",
      "signal_type": "reddit_pain_request",
      "market": "US",
      "platform_hint": "WebApp",
      "title": "[r/selfhosted] I built Phantomless: a lightweight, single-binary Rust alternative to Phantombuster (Docker + SQLite, no headless browser)",
      "summary": "Subreddit r/selfhosted (1 pts, 1 bình luận). Tín hiệu khớp: alternative to, i built. Nội dung: If you run scheduled web scraping, lead enrichment, or page monitoring jobs, most SaaS tools (like Phantombuster) charge $69+/mo and cap your execution minutes or export rows.\n\nI built **Phantomless** as an open-source (AGPL-3.0), self-hosted alternative designed to run comfortably on a cheap VPS or home server:\n\n* **Zero external dependencies:** Single Rust binary + embedded SQLite. No Postgres, Redis, or Chromium containers.\n* **Built-in templates:** Comes with `email_finder`, `css_scraper` (with u/attr extraction and relative URL resolution), and `company_enricher`.\n* **Scheduling & Webhooks:** Run on-demand or on a schedule, export RFC 4180 CSV / JSON, or pipe results straight into n8n / Make via webhooks.\n* **Proxy support:** Global or per-job HTTP/HTTPS/SOCKS5 proxies.\n\n**Quickstart:** `docker run -p 3000:3000` [`ghcr.io/hayderhekmat/phantomless:latest`](http://ghcr.io/hayderhekmat/phantomless:latest)\n\nRepo:[https://github.com/HayderHekmat/phantomless](https://github.com/HayderHekmat/phantomless)\n\nWould love feedback from the community—especially on what built-in templates you'd want to see added next.",
      "url": "https://www.reddit.com/r/selfhosted/comments/1yh25ly/i_built_phantomless_a_lightweight_singlebinary/",
      "engagement_score": 85.2,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "subreddit": "selfhosted",
        "upvotes": 1,
        "comments": 1,
        "matched_signals": [
          "alternative to",
          "i built"
        ]
      }
    },
    {
      "id": "81dc02627f485f5a0c7b",
      "source_bot": "launch_wrapper_bot",
      "source_name": "GitHub Trending (WebApp Micro-SaaS/PWA)",
      "signal_type": "github_wrapper_candidate",
      "market": "US",
      "platform_hint": "WebApp",
      "title": "[GitHub 290★ | TypeScript] NathanP278/openCalory",
      "summary": "Repo mới tạo gần đây đạt 290★ (TypeScript). Topics: calorie-tracker, fitness-app, health, macro-tracker, nutrition, open-source. Mô tả: Free, self-hostable, offline-first calorie & macro tracker PWA with adaptive TDEE, SQLite/Turso sync, and BYOK AI meal scanning.. Góc khai thác: WebApp/PWA mã nguồn mở đang hot → Có thể triển khai SaaS hoặc đóng gói thành Android App.",
      "url": "https://github.com/NathanP278/openCalory",
      "engagement_score": 85.2,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "stars": 290,
        "language": "TypeScript",
        "topics": [
          "calorie-tracker",
          "fitness-app",
          "health",
          "macro-tracker",
          "nutrition",
          "open-source",
          "pwa",
          "self-hosted"
        ],
        "category": "WebApp Micro-SaaS/PWA"
      }
    },
    {
      "id": "d97004274e4ec159b47c",
      "source_bot": "launch_wrapper_bot",
      "source_name": "Dev.to #showdev",
      "signal_type": "devto_indie_launch",
      "market": "US",
      "platform_hint": "Android + Web",
      "title": "[Dev.to 245♥] DEV Wrapped 2026: A Little Year-End Surprise for Our Community ❤️",
      "summary": "Bài viết indie dev trên Dev.to (#showdev, 245 reactions): 🎉 Try DEV Wrapped 2026: DEV Wrapped 2026   TL;DR  I built DEV Wrapped 2026, a little year-end recap...",
      "url": "https://dev.to/hemapriya_kanagala/dev-wrapped-2026-a-little-year-end-surprise-for-our-community-16la",
      "engagement_score": 85.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "tag": "showdev",
        "reactions": 245
      }
    },
    {
      "id": "3b9aa08317ccbfffbdb1",
      "source_bot": "launch_wrapper_bot",
      "source_name": "Dev.to #showdev",
      "signal_type": "devto_indie_launch",
      "market": "US",
      "platform_hint": "Android + Web",
      "title": "[Dev.to 119♥] DEVengers Pushing to the Theoretical Limits with Exclusive Early Access Organization Features on DEV!",
      "summary": "Bài viết indie dev trên Dev.to (#showdev, 119 reactions): Hello everyone!  Some of you may already seen the message of the status of our...",
      "url": "https://dev.to/devengers/devengers-pushing-to-the-theoretical-limits-with-exclusive-early-access-organization-features-on-m55",
      "engagement_score": 85.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "tag": "showdev",
        "reactions": 119
      }
    },
    {
      "id": "3f7da750251a3f3f6393",
      "source_bot": "launch_wrapper_bot",
      "source_name": "Product Hunt Daily",
      "signal_type": "product_hunt_launch",
      "market": "US",
      "platform_hint": "Android + Web",
      "title": "[Product Hunt #1] Nano Banana 3",
      "summary": "Sản phẩm mới launch trên Product Hunt: Nano Banana 3. Mô tả: Google's image model with 8K output, transparency and layers Discussion | Link. Đánh giá khả năng làm bản Android gọn nhẹ / offline hoặc bản Việt hóa.",
      "url": "https://www.producthunt.com/products/nano-banana-3-6",
      "engagement_score": 84.5,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "rank": 1
      }
    },
    {
      "id": "946172245da7c4b83584",
      "source_bot": "launch_wrapper_bot",
      "source_name": "GitHub Trending (WebApp Micro-SaaS/PWA)",
      "signal_type": "github_wrapper_candidate",
      "market": "US",
      "platform_hint": "Android",
      "title": "[GitHub 273★ | Kotlin] Ckxkx/account-atlas",
      "summary": "Repo mới tạo gần đây đạt 273★ (Kotlin). Topics: account-manager, android, ios, jetpack-compose, pwa, swiftui. Mô tả: 记清每个邮箱、手机号注册/绑定了哪些网站和 App · 网页 + iOS + 安卓三端，原生 SwiftUI / Jetpack Compose，加密同步互通. Góc khai thác: Mã nguồn mở Android tăng sao nhanh → Tham khảo kiến trúc/Clone cải tiến UX lên Play Store.",
      "url": "https://github.com/Ckxkx/account-atlas",
      "engagement_score": 83.8,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "stars": 273,
        "language": "Kotlin",
        "topics": [
          "account-manager",
          "android",
          "ios",
          "jetpack-compose",
          "pwa",
          "swiftui"
        ],
        "category": "WebApp Micro-SaaS/PWA"
      }
    },
    {
      "id": "dfd73104b43246447e45",
      "source_bot": "launch_wrapper_bot",
      "source_name": "Product Hunt Daily",
      "signal_type": "product_hunt_launch",
      "market": "US",
      "platform_hint": "Android + Web",
      "title": "[Product Hunt #2] Nekomi",
      "summary": "Sản phẩm mới launch trên Product Hunt: Nekomi. Mô tả: Mixed-language AI subtitles on web, Premiere & Resolve Discussion | Link. Đánh giá khả năng làm bản Android gọn nhẹ / offline hoặc bản Việt hóa.",
      "url": "https://www.producthunt.com/products/nekomi",
      "engagement_score": 83.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "rank": 2
      }
    },
    {
      "id": "d40f97569e59cfb8df15",
      "source_bot": "launch_wrapper_bot",
      "source_name": "Product Hunt Daily",
      "signal_type": "product_hunt_launch",
      "market": "US",
      "platform_hint": "Android + Web",
      "title": "[Product Hunt #3] Switch for Claude",
      "summary": "Sản phẩm mới launch trên Product Hunt: Switch for Claude. Mô tả: Every Claude account open at once, with live usage limits Discussion | Link. Đánh giá khả năng làm bản Android gọn nhẹ / offline hoặc bản Việt hóa.",
      "url": "https://www.producthunt.com/products/switch-for-claude",
      "engagement_score": 83.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "rank": 2
      }
    },
    {
      "id": "df5722b102f3fbc02212",
      "source_bot": "launch_wrapper_bot",
      "source_name": "Product Hunt Daily",
      "signal_type": "product_hunt_launch",
      "market": "US",
      "platform_hint": "Android + Web",
      "title": "[Product Hunt #6] FluidCut",
      "summary": "Sản phẩm mới launch trên Product Hunt: FluidCut. Mô tả: Edit video from inside Claude with plain words Discussion | Link. Đánh giá khả năng làm bản Android gọn nhẹ / offline hoặc bản Việt hóa.",
      "url": "https://www.producthunt.com/products/fluidcut",
      "engagement_score": 81.5,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "rank": 3
      }
    },
    {
      "id": "c2546744b6e5f92309e0",
      "source_bot": "launch_wrapper_bot",
      "source_name": "GitHub Trending (WebApp Micro-SaaS/PWA)",
      "signal_type": "github_wrapper_candidate",
      "market": "US",
      "platform_hint": "WebApp",
      "title": "[GitHub 228★ | TypeScript] luohui1/CETPath",
      "summary": "Repo mới tạo gần đây đạt 228★ (TypeScript). Topics: ai-agent, cet4, cet6, english-learning, fsrs, kaoyan. Mô tả: 英语之道 (CETPath)：AI 驱动的四六级与考研英语真题工具 · 原卷做题、AI 助教讲题与记忆树背词. Góc khai thác: WebApp/PWA mã nguồn mở đang hot → Có thể triển khai SaaS hoặc đóng gói thành Android App.",
      "url": "https://github.com/luohui1/CETPath",
      "engagement_score": 80.2,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "stars": 228,
        "language": "TypeScript",
        "topics": [
          "ai-agent",
          "cet4",
          "cet6",
          "english-learning",
          "fsrs",
          "kaoyan",
          "pwa"
        ],
        "category": "WebApp Micro-SaaS/PWA"
      }
    },
    {
      "id": "70294cc865fa80b02fdd",
      "source_bot": "store_clone_bot",
      "source_name": "App Store VN (top-paid)",
      "signal_type": "ios_top_paid_proven",
      "market": "VN",
      "platform_hint": "iOS->Android Port",
      "title": "[iOS #1 VN | Giá: 59.000đ] ROLLIE'S: 35mm Film Camera — Photo & Video",
      "summary": "App iOS #1 bảng top-paid tại VN: ROLLIE'S: 35mm Film Camera | Giá: 59.000đ (Dev: 마야크루). Thể loại: Photo & Video. App TRẢ PHÍ (59.000đ) đang lọt Top #1 iOS VN (Android: ROLLIE'S: Máy Ảnh Film 35mm - 4.78★) → Chứng minh khách sẵn sàng trả tiền. Mô tả App Store: A little camera shop in your pocket.\n\nChoose a camera. Pick a lens. Load a roll. Every combination has its own look, baked live into the viewfinder before you ever press the shutter. No sliders, no presets to scroll: you compose the feel by choosing your gear, the way you would with real film.\n\nA roll is 36 shots, and there is always another: every film on the shelf is yours, roll after roll.\n\n• A real optical pipeline — body colour science, lens",
      "url": "https://apps.apple.com/vn/app/rollies-35mm-film-camera/id6805318319?uo=2",
      "engagement_score": 80.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "ios_rank": 1,
        "chart_type": "top-paid",
        "price": "59.000đ",
        "artist": "마야크루",
        "genres": [
          "Photo & Video"
        ],
        "play_check": {
          "status": "exists",
          "android_title": "ROLLIE'S: Máy Ảnh Film 35mm",
          "android_id": "com.mayacrew.rolliescam",
          "android_score": 4.78,
          "android_installs": "10.000+"
        }
      }
    },
    {
      "id": "df810125a8e5f9e7e664",
      "source_bot": "store_clone_bot",
      "source_name": "App Store VN (top-paid)",
      "signal_type": "ios_top_paid_proven",
      "market": "VN",
      "platform_hint": "iOS->Android Port",
      "title": "[iOS #3 VN | Giá: 59.000đ] YoungPhoto - Aesthetic Camera — Photo & Video",
      "summary": "App iOS #3 bảng top-paid tại VN: YoungPhoto - Aesthetic Camera | Giá: 59.000đ (Dev: Seungyun Kim). Thể loại: Photo & Video. App TRẢ PHÍ (59.000đ) đang lọt Top #3 iOS VN (Android: YoungPhoto - Aesthetic Camera - 0.0★) → Chứng minh khách sẵn sàng trả tiền. Mô tả App Store: Hi :) I’m YoungPhoto, a photography creator who makes taking better photos easier for over 400K followers.\n\nOver the years, I’ve shared content about photo composition, color, and shooting tips. Now, I’ve created a photo app you can use in real life, right when you’re taking a picture.\n\nThe composition ideas and color filter tips you’ve seen on social media are now available directly in the app, so you can view them, follow them, and shoot in rea",
      "url": "https://apps.apple.com/vn/app/youngphoto-aesthetic-camera/id6763737180?uo=2",
      "engagement_score": 80.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "ios_rank": 3,
        "chart_type": "top-paid",
        "price": "59.000đ",
        "artist": "Seungyun Kim",
        "genres": [
          "Photo & Video"
        ],
        "play_check": {
          "status": "exists",
          "android_title": "YoungPhoto - Aesthetic Camera",
          "android_id": "com.seesun.youngphoto",
          "android_score": 0.0,
          "android_installs": "10.000+"
        }
      }
    },
    {
      "id": "5a32442f2be6d86013d7",
      "source_bot": "store_clone_bot",
      "source_name": "App Store VN (top-paid)",
      "signal_type": "ios_top_paid_proven",
      "market": "VN",
      "platform_hint": "iOS->Android Port",
      "title": "[iOS #10 VN | Giá: 59.000đ] Guzheng Master — Music",
      "summary": "App iOS #10 bảng top-paid tại VN: Guzheng Master | Giá: 59.000đ (Dev: SENSOR NOTES JOINT STOCK COMPANY). Thể loại: Music. App TRẢ PHÍ (59.000đ) đang lọt Top #10 iOS VN (Android: Guzheng Master: Đàn Tranh - 4.19★) → Chứng minh khách sẵn sàng trả tiền. Mô tả App Store: With the Guzheng Master, it will be an indispensable application for professional Guzheng players. With Guzheng Master, you have a real virtual pro music instrument right in your pocket! No need to carry your instrument all the time, you can start jamming at any time, play riffs tabs and chords anywhere, anytime.\n\nFeatures:\n- Full string guzheng with 21 string.\n- Playing techniques for Right Hand: Pluck, Gliss, Tremolo(Shake/摇指) / Automatic Tremo",
      "url": "https://apps.apple.com/vn/app/guzheng-master/id6443844221?uo=2",
      "engagement_score": 80.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "ios_rank": 10,
        "chart_type": "top-paid",
        "price": "59.000đ",
        "artist": "SENSOR NOTES JOINT STOCK COMPANY",
        "genres": [
          "Music"
        ],
        "play_check": {
          "status": "exists",
          "android_title": "Guzheng Master: Đàn Tranh",
          "android_id": "com.sensornotes.guzhengmaster",
          "android_score": 4.19,
          "android_installs": "10.000+"
        }
      }
    },
    {
      "id": "ddd8f5866c2d224273d2",
      "source_bot": "launch_wrapper_bot",
      "source_name": "Product Hunt Daily",
      "signal_type": "product_hunt_launch",
      "market": "US",
      "platform_hint": "Android + Web",
      "title": "[Product Hunt #4] Solid",
      "summary": "Sản phẩm mới launch trên Product Hunt: Solid. Mô tả: Autonomymaxxing your business. Discussion | Link. Đánh giá khả năng làm bản Android gọn nhẹ / offline hoặc bản Việt hóa.",
      "url": "https://www.producthunt.com/products/solid-3",
      "engagement_score": 80.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "rank": 4
      }
    },
    {
      "id": "b8930b301597bfcc75cb",
      "source_bot": "launch_wrapper_bot",
      "source_name": "Product Hunt Daily",
      "signal_type": "product_hunt_launch",
      "market": "US",
      "platform_hint": "Android + Web",
      "title": "[Product Hunt #7] Termi",
      "summary": "Sản phẩm mới launch trên Product Hunt: Termi. Mô tả: A macOS terminal for coding agents Discussion | Link. Đánh giá khả năng làm bản Android gọn nhẹ / offline hoặc bản Việt hóa.",
      "url": "https://www.producthunt.com/products/termi-3",
      "engagement_score": 80.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "rank": 4
      }
    },
    {
      "id": "20bbfa2a4614b1611d68",
      "source_bot": "launch_wrapper_bot",
      "source_name": "Product Hunt Daily",
      "signal_type": "product_hunt_launch",
      "market": "US",
      "platform_hint": "Android + Web",
      "title": "[Product Hunt #5] Cora by Canva",
      "summary": "Sản phẩm mới launch trên Product Hunt: Cora by Canva. Mô tả: Canva's AI agent that builds whole projects, fully editable Discussion | Link. Đánh giá khả năng làm bản Android gọn nhẹ / offline hoặc bản Việt hóa.",
      "url": "https://www.producthunt.com/products/canva",
      "engagement_score": 78.5,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "rank": 5
      }
    },
    {
      "id": "3b328b8091f2c46e39b8",
      "source_bot": "launch_wrapper_bot",
      "source_name": "Product Hunt Daily",
      "signal_type": "product_hunt_launch",
      "market": "US",
      "platform_hint": "Android + Web",
      "title": "[Product Hunt #9] Switch AI",
      "summary": "Sản phẩm mới launch trên Product Hunt: Switch AI. Mô tả: Your AI agents are now teammates in Slack or Teams Discussion | Link. Đánh giá khả năng làm bản Android gọn nhẹ / offline hoặc bản Việt hóa.",
      "url": "https://www.producthunt.com/products/switch-11",
      "engagement_score": 78.5,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "rank": 5
      }
    },
    {
      "id": "218f934b7d9af6ddb8a8",
      "source_bot": "launch_wrapper_bot",
      "source_name": "Product Hunt Daily",
      "signal_type": "product_hunt_launch",
      "market": "US",
      "platform_hint": "Android + Web",
      "title": "[Product Hunt #10] Blutui",
      "summary": "Sản phẩm mới launch trên Product Hunt: Blutui. Mô tả: The all-in-one CMS for every site your agency builds Discussion | Link. Đánh giá khả năng làm bản Android gọn nhẹ / offline hoặc bản Việt hóa.",
      "url": "https://www.producthunt.com/products/blutui",
      "engagement_score": 77.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "rank": 6
      }
    },
    {
      "id": "42f36a0386844612439b",
      "source_bot": "demand_radar_bot",
      "source_name": "Google Autocomplete (US)",
      "signal_type": "search_demand_cluster",
      "market": "US",
      "platform_hint": "Android",
      "title": "[Search Demand US] Cụm từ khóa: 'best android app for' (29 gợi ý)",
      "summary": "Người dùng US đang tìm kiếm thực tế trên Google quanh cụm 'best android app for': best android app for airpods pro 3 | best android app for drawing with pen | best android app for playing music files | best android app for writing a book | best android app for counting steps | best android app for video editing | best android app for recording live music | best android app for sports scores | best android app for photo editing | best android app for reading pdf books | best android app for video calls | best android app for video editing free | best android app for video color grading | best android app for video recording | best android app for video download | best android app for video player | best android app for video compression | best android app for video",
      "url": "https://www.google.com/search?q=best+android+app+for",
      "engagement_score": 76.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "seed": "best android app for ",
        "lang": "en",
        "suggestions": [
          "best android app for airpods pro 3",
          "best android app for drawing with pen",
          "best android app for playing music files",
          "best android app for writing a book",
          "best android app for counting steps",
          "best android app for video editing",
          "best android app for recording live music",
          "best android app for sports scores",
          "best android app for photo editing",
          "best android app for reading pdf books",
          "best android app for video calls",
          "best android app for video editing free",
          "best android app for video color grading",
          "best android app for video recording",
          "best android app for video download",
          "best android app for video player",
          "best android app for video compression",
          "best android app for video",
          "best android app for video stabilization",
          "best android app for file transfer"
        ]
      }
    },
    {
      "id": "07ea6b464e336429ea8e",
      "source_bot": "demand_radar_bot",
      "source_name": "Google Autocomplete (US)",
      "signal_type": "search_demand_cluster",
      "market": "US",
      "platform_hint": "Android",
      "title": "[Search Demand US] Cụm từ khóa: 'offline android app for' (21 gợi ý)",
      "summary": "Người dùng US đang tìm kiếm thực tế trên Google quanh cụm 'offline android app for': best offline android apps for kids | offline app for android | android app for offline music | offline app for android free download | android app for offline maps | offline radio app for android | offline ai app for android | offline karaoke app for android | offline translator app for android | offline music app for android free download | offline videoke app for android | offline videoke app for android free download | offline video app for android | offline video editing app for android | offline video downloader app for android | offline video editing app for android free download | offline video editor app for android free | offline video calling app for android",
      "url": "https://www.google.com/search?q=offline+android+app+for",
      "engagement_score": 76.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "seed": "offline android app for ",
        "lang": "en",
        "suggestions": [
          "best offline android apps for kids",
          "offline app for android",
          "android app for offline music",
          "offline app for android free download",
          "android app for offline maps",
          "offline radio app for android",
          "offline ai app for android",
          "offline karaoke app for android",
          "offline translator app for android",
          "offline music app for android free download",
          "offline videoke app for android",
          "offline videoke app for android free download",
          "offline video app for android",
          "offline video editing app for android",
          "offline video downloader app for android",
          "offline video editing app for android free download",
          "offline video editor app for android free",
          "offline video calling app for android",
          "offline video editing app for android apk",
          "offline video editor app for android"
        ]
      }
    },
    {
      "id": "c84df708f7079506d6f4",
      "source_bot": "demand_radar_bot",
      "source_name": "Google Autocomplete (US)",
      "signal_type": "search_demand_cluster",
      "market": "US",
      "platform_hint": "Android",
      "title": "[Search Demand US] Cụm từ khóa: 'free android app without ads' (8 gợi ý)",
      "summary": "Người dùng US đang tìm kiếm thực tế trên Google quanh cụm 'free android app without ads': free android music app without ads | best free android weather app without ads | best free android music app without ads | best free sudoku app without ads android | free volume booster app for android without ads | are there any apps without ads | free word alternative for android | free weather apps without ads",
      "url": "https://www.google.com/search?q=free+android+app+without+ads",
      "engagement_score": 76.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "seed": "free android app without ads ",
        "lang": "en",
        "suggestions": [
          "free android music app without ads",
          "best free android weather app without ads",
          "best free android music app without ads",
          "best free sudoku app without ads android",
          "free volume booster app for android without ads",
          "are there any apps without ads",
          "free word alternative for android",
          "free weather apps without ads"
        ]
      }
    },
    {
      "id": "da709d3b09ebd8e9cbd2",
      "source_bot": "demand_radar_bot",
      "source_name": "Google Autocomplete (US)",
      "signal_type": "search_demand_cluster",
      "market": "US",
      "platform_hint": "Android",
      "title": "[Search Demand US] Cụm từ khóa: 'android alternative to' (19 gợi ý)",
      "summary": "Người dùng US đang tìm kiếm thực tế trên Google quanh cụm 'android alternative to': android alternative to airtag | android alternative to procreate | android alternative to ipad mini | android alternative to facetime | android alternative to firestick | android alternative to apple watch | android alternative to google messages | android alternative to ipad | android alternative to apple pay | android alternative to forscore | android equivalent of files | android alternative file manager | alternative android file transfer mac | alternative android file transfer | best alternative to android file transfer for mac | free alternative to android file transfer | alternative to android | alternative to android studio",
      "url": "https://www.google.com/search?q=android+alternative+to",
      "engagement_score": 76.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "seed": "android alternative to ",
        "lang": "en",
        "suggestions": [
          "android alternative to airtags",
          "android alternative to facetime",
          "android alternative to procreate",
          "android alternative to ipad mini",
          "android alternative to google messages",
          "android alternative to apple watch",
          "android alternative to apple pay",
          "android alternative to forscore",
          "android alternative to google maps",
          "android alternative to find my",
          "android equivalent of files",
          "android alternative file manager",
          "alternative android file transfer mac",
          "alternative to android",
          "alternative to android studio",
          "free word alternative for android"
        ]
      }
    },
    {
      "id": "165333c82ed8d0da82db",
      "source_bot": "demand_radar_bot",
      "source_name": "Google Autocomplete (US)",
      "signal_type": "search_demand_cluster",
      "market": "US",
      "platform_hint": "WebApp",
      "title": "[Search Demand US] Cụm từ khóa: 'free online tool to' (29 gợi ý)",
      "summary": "Người dùng US đang tìm kiếm thực tế trên Google quanh cụm 'free online tool to': free online tool to remove background from image | free online tool to combine pdf files | free online tool to reduce pdf file size | free online tool to resize images | free online tool to make passport size photo | free online tool to extract audio from video | free online tool to remove background noise from audio | free online tool to download youtube videos | free online tool to merge videos | free online tool to convert pdf to word | free online tool to enhance video quality | free online tool to compress video | free online tool to reduce video size | free online tool to cut video | free online tool to edit videos | free online tool to trim video | free online tool to create videos | free online tool to reduce video file size",
      "url": "https://www.google.com/search?q=free+online+tool+to",
      "engagement_score": 76.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "seed": "free online tool to ",
        "lang": "en",
        "suggestions": [
          "free online tool to remove background from image",
          "free online tool to combine pdf files",
          "free online tool to reduce pdf file size",
          "free online tool to resize images",
          "free online tool to make passport size photo",
          "free online tool to extract audio from video",
          "free online tool to remove background noise from audio",
          "free online tool to download youtube videos",
          "free online tool to merge videos",
          "free online tool to convert pdf to word",
          "free online tool to enhance video quality",
          "free online tool to compress video",
          "free online tool to reduce video size",
          "free online tool to cut video",
          "free online tool to edit videos",
          "free online tool to trim video",
          "free online tool to create videos",
          "free online tool to reduce video file size",
          "free online tool to crop video",
          "free online tool to merge pdf files"
        ]
      }
    },
    {
      "id": "8b7135609f42c1c9fa6f",
      "source_bot": "demand_radar_bot",
      "source_name": "Google Autocomplete (US)",
      "signal_type": "search_demand_cluster",
      "market": "US",
      "platform_hint": "Android",
      "title": "[Search Demand US] Cụm từ khóa: 'simple tracker app for' (5 gợi ý)",
      "summary": "Người dùng US đang tìm kiếm thực tế trên Google quanh cụm 'simple tracker app for': simple expense tracker app for iphone | simple period tracker app for teens | simple time tracker app for iphone | simple app to track daily expenses | simple app to track work hours",
      "url": "https://www.google.com/search?q=simple+tracker+app+for",
      "engagement_score": 76.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "seed": "simple tracker app for ",
        "lang": "en",
        "suggestions": [
          "simple expense tracker app for iphone",
          "simple period tracker app for teens",
          "simple time tracker app for iphone",
          "simple app to track daily expenses",
          "simple app to track work hours"
        ]
      }
    },
    {
      "id": "47463b6a294c7e5ddcff",
      "source_bot": "pain_hunter_bot",
      "source_name": "Reddit r/saas",
      "signal_type": "reddit_pain_request",
      "market": "US",
      "platform_hint": "Web",
      "title": "[r/saas] Vanta and Drata were too expensive for me, so I built my own.",
      "summary": "Subreddit r/saas (1 pts, 0 bình luận). Tín hiệu khớp: tired of, request, i built. Nội dung: I'm running a beta to get outside users/MSP's with multiple clients to test it, and see if it's valuable. Beta accounts are free, with every feature and no limit on clients, in return for occasional feedback. \n\nI'm the founder, so this is my own project. I do compliance for a living and got tired of chasing screenshots and retyping things into spreadsheets every day. Vanta and Drata were too expensive for me, so I built my own.\n\nThe idea for MSPs: you already manage your clients' IT. With this you can handle their compliance too, so you control both sides, even if you don't have a deep compliance background.\n\nHow it does that:\n\n* **It tells you what to do.** Pick a framework (SOC 2, HIPAA, PCI DSS, CMMC, nearly 50 in all) and it shows each client's gaps and the next step.\n* **It connects to the tools you already run.** Microsoft 365, Google Workspace, NinjaOne, Huntress, SentinelOne and more. Read-only. It pulls the information so you stop chasing screenshots.\n* **It writes the policies.** A full set from templates, filled in with the client's details. People sign off through an emailed link, no account needed.\n* **It gets clients ready for audits.** Evidence, request lists and a p",
      "url": "https://www.reddit.com/r/SaaS/comments/1yh8ckt/vanta_and_drata_were_too_expensive_for_me_so_i/",
      "engagement_score": 74.4,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "subreddit": "saas",
        "upvotes": 1,
        "comments": 0,
        "matched_signals": [
          "tired of",
          "request",
          "i built"
        ]
      }
    },
    {
      "id": "004cc727e4f4aece505f",
      "source_bot": "launch_wrapper_bot",
      "source_name": "Product Hunt Daily",
      "signal_type": "product_hunt_launch",
      "market": "US",
      "platform_hint": "Android + Web",
      "title": "[Product Hunt #8] Mina 2.0",
      "summary": "Sản phẩm mới launch trên Product Hunt: Mina 2.0. Mô tả: AI sales teammate that works the whole call with your reps Discussion | Link. Đánh giá khả năng làm bản Android gọn nhẹ / offline hoặc bản Việt hóa.",
      "url": "https://www.producthunt.com/products/mina-meeting-assistant",
      "engagement_score": 74.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "rank": 8
      }
    },
    {
      "id": "f226ad65a2062078ec1b",
      "source_bot": "demand_radar_bot",
      "source_name": "Google Autocomplete (VN)",
      "signal_type": "search_demand_cluster",
      "market": "VN",
      "platform_hint": "Android",
      "title": "[Search Demand VN] Cụm từ khóa: 'ứng dụng điện thoại giúp' (3 gợi ý)",
      "summary": "Người dùng VN đang tìm kiếm thực tế trên Google quanh cụm 'ứng dụng điện thoại giúp': ứng dụng giúp điện thoại mượt hơn | ứng dụng giúp điện thoại sạc nhanh hơn | ứng dụng giúp tăng dung lượng điện thoại",
      "url": "https://www.google.com/search?q=%E1%BB%A9ng+d%E1%BB%A5ng+%C4%91i%E1%BB%87n+tho%E1%BA%A1i+gi%C3%BAp",
      "engagement_score": 74.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "seed": "ứng dụng điện thoại giúp ",
        "lang": "vi",
        "suggestions": [
          "ứng dụng giúp điện thoại mượt hơn",
          "ứng dụng giúp điện thoại sạc nhanh hơn",
          "ứng dụng giúp tăng dung lượng điện thoại"
        ]
      }
    },
    {
      "id": "7ec99cd5c165dd08f4d1",
      "source_bot": "demand_radar_bot",
      "source_name": "Google Autocomplete (VN)",
      "signal_type": "search_demand_cluster",
      "market": "VN",
      "platform_hint": "Android",
      "title": "[Search Demand VN] Cụm từ khóa: 'app offline miễn phí' (10 gợi ý)",
      "summary": "Người dùng VN đang tìm kiếm thực tế trên Google quanh cụm 'app offline miễn phí': app nghe nhạc offline miễn phí | app đọc truyện offline miễn phí | app nghe nhạc offline miễn phí cho iphone | app đọc sách offline miễn phí | app nghe nhạc offline miễn phí cho android | app tải nhạc offline miễn phí | app xem phim offline miễn phí | app nghe nhạc offline miễn phí download | app nghe nhạc offline miễn phí không quảng cáo | app đọc truyện tranh offline miễn phí",
      "url": "https://www.google.com/search?q=app+offline+mi%E1%BB%85n+ph%C3%AD",
      "engagement_score": 74.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "seed": "app offline miễn phí ",
        "lang": "vi",
        "suggestions": [
          "app nghe nhạc offline miễn phí",
          "app đọc truyện offline miễn phí",
          "app nghe nhạc offline miễn phí cho iphone",
          "app đọc sách offline miễn phí",
          "app nghe nhạc offline miễn phí cho android",
          "app tải nhạc offline miễn phí",
          "app xem phim offline miễn phí",
          "app nghe nhạc offline miễn phí download",
          "app nghe nhạc offline miễn phí không quảng cáo",
          "app đọc truyện tranh offline miễn phí"
        ]
      }
    },
    {
      "id": "e08633aedb67ba7c66d7",
      "source_bot": "demand_radar_bot",
      "source_name": "Google Autocomplete (VN)",
      "signal_type": "search_demand_cluster",
      "market": "VN",
      "platform_hint": "Android",
      "title": "[Search Demand VN] Cụm từ khóa: 'phần mềm quản lý trên điện thoại' (10 gợi ý)",
      "summary": "Người dùng VN đang tìm kiếm thực tế trên Google quanh cụm 'phần mềm quản lý trên điện thoại': phần mềm quản lý trên điện thoại | phần mềm quản lý hụi trên điện thoại | phần mềm quản lý page trên điện thoại | phần mềm quản lý kho trên điện thoại | phần mềm quản lý con trên điện thoại | phần mềm quản lý camera trên điện thoại | phần mềm quản lý tiền trên điện thoại | phần mềm quản lý vps trên điện thoại | phần mềm quản lý bán hàng trên điện thoại | phần mềm quản lý máy tính trên điện thoại",
      "url": "https://www.google.com/search?q=ph%E1%BA%A7n+m%E1%BB%81m+qu%E1%BA%A3n+l%C3%BD+tr%C3%AAn+%C4%91i%E1%BB%87n+tho%E1%BA%A1i",
      "engagement_score": 74.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "seed": "phần mềm quản lý trên điện thoại ",
        "lang": "vi",
        "suggestions": [
          "phần mềm quản lý trên điện thoại",
          "phần mềm quản lý hụi trên điện thoại",
          "phần mềm quản lý page trên điện thoại",
          "phần mềm quản lý kho trên điện thoại",
          "phần mềm quản lý con trên điện thoại",
          "phần mềm quản lý camera trên điện thoại",
          "phần mềm quản lý tiền trên điện thoại",
          "phần mềm quản lý vps trên điện thoại",
          "phần mềm quản lý bán hàng trên điện thoại",
          "phần mềm quản lý con cái trên điện thoại"
        ]
      }
    },
    {
      "id": "c9661e54626ba74b35df",
      "source_bot": "demand_radar_bot",
      "source_name": "Google Autocomplete (VN)",
      "signal_type": "search_demand_cluster",
      "market": "VN",
      "platform_hint": "Android",
      "title": "[Search Demand VN] Cụm từ khóa: 'app tính' (21 gợi ý)",
      "summary": "Người dùng VN đang tìm kiếm thực tế trên Google quanh cụm 'app tính': app tính điểm bida | app tính calo free | app tính calo chuẩn | app tính điểm chơi bài | app tính điểm gpa đại học | app tính gpa | app tính calo bằng hình ảnh | app tính điểm đại nam | app tính điểm phenikaa | app tính điểm pickleball | app tính tiền đánh bài | app tính tiền bảo hiểm xã hội | app tính tiền chi tiêu hàng tháng | app tính tiền lãi ngân hàng | app tính tiền đi du lịch | app tính tiền ghép pet steal an egg | app tính tiền trọ | app tính tiền pet trong steal an egg",
      "url": "https://www.google.com/search?q=app+t%C3%ADnh",
      "engagement_score": 74.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "seed": "app tính ",
        "lang": "vi",
        "suggestions": [
          "app tính giờ rubik",
          "app tính calo",
          "app tính thời gian giải rubik",
          "app tính giờ giải rubik",
          "app tính điểm",
          "app tính calo miễn phí",
          "app tính điểm bida",
          "app tính bmi",
          "app tính lương giáo viên",
          "app tính bảo hiểm xã hội",
          "app tính tiền điện",
          "app tính tiền",
          "app tính tiền miễn phí",
          "app tính tiền taxi",
          "app tính tiền bhxh",
          "app tính tiền đi chơi nhóm",
          "app tính tiền lương",
          "app tính tiền nước",
          "app tính tiền đánh bài",
          "app tính tiền lúa"
        ]
      }
    },
    {
      "id": "c8227ef36add7fcafec1",
      "source_bot": "launch_wrapper_bot",
      "source_name": "Dev.to #showdev",
      "signal_type": "devto_indie_launch",
      "market": "US",
      "platform_hint": "Android + Web",
      "title": "[Dev.to 35♥] From a feed full of Fable 5.2 demos to a 20-episode Indian epic: how I built \"The Eighteen Days\"",
      "summary": "Bài viết indie dev trên Dev.to (#showdev, 35 reactions): कर्मण्येवाधिकारस्ते मा फलेषु कदाचन। मा कर्मफलहेतुर्भूर्मा ते सङ्गोऽस्त्वकर्मणि॥  You have a right to...",
      "url": "https://dev.to/amananandrai/from-a-feed-full-of-fable-52-demos-to-a-20-episode-indian-epic-how-i-built-the-eighteen-days-14mm",
      "engagement_score": 72.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "tag": "showdev",
        "reactions": 35
      }
    },
    {
      "id": "10ef5aa20148cabd9324",
      "source_bot": "pain_hunter_bot",
      "source_name": "Reddit r/saas",
      "signal_type": "reddit_pain_request",
      "market": "US",
      "platform_hint": "Web",
      "title": "[r/saas] Before I pay, is Venngage worth it? Reviews and pricing from you would help",
      "summary": "Subreddit r/saas (3 pts, 4 bình luận). Tín hiệu khớp: free tool. Nội dung: I make about 6 infographics a month for our newsletter. I use a free tool now, but I’m annoyed since the downloads are locked. I keep fixing things by hand.\n\nI’m looking at a paid editor and most reviews I find just show the first draft. I just wanna know what happens when you change a chart or shorten a heading. Do you have to start over?\n\nAlso, how do you compare paying by the month vs by the year when it's just me?",
      "url": "https://www.reddit.com/r/SaaS/comments/1yh63nj/before_i_pay_is_venngage_worth_it_reviews_and/",
      "engagement_score": 70.4,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "subreddit": "saas",
        "upvotes": 3,
        "comments": 4,
        "matched_signals": [
          "free tool"
        ]
      }
    },
    {
      "id": "dd73a06a28c5442263b1",
      "source_bot": "demand_radar_bot",
      "source_name": "Google Trends US",
      "signal_type": "trends_spike",
      "market": "US",
      "platform_hint": "Android + Web",
      "title": "[Google Trends US] Xu hướng tìm kiếm nổi bật hôm nay",
      "summary": "Từ khóa đang tăng vọt trên Google Trends US (có thể đánh ngách app ăn trend / tool tra cứu nhanh): gta vi game (1000+)",
      "url": "https://trends.google.com/trending?geo=US",
      "engagement_score": 70.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "matched_tech_trends": [
          "gta vi game (1000+)"
        ],
        "top_trends": [
          "aaron taylor johnson (200+)",
          "robert downey jr (500+)",
          "jeff probst (200+)",
          "new mexico state basketball (200+)",
          "trezher jennings (200+)",
          "mason falslev (500+)",
          "corey rocchiccioli (2000+)",
          "marathon (200+)",
          "doomsday cast (200+)",
          "gta vi game (1000+)"
        ]
      }
    },
    {
      "id": "a9dd6bac19c1c2f0dae2",
      "source_bot": "demand_radar_bot",
      "source_name": "Google Trends VN",
      "signal_type": "trends_spike",
      "market": "VN",
      "platform_hint": "Android + Web",
      "title": "[Google Trends VN] Xu hướng tìm kiếm nổi bật hôm nay",
      "summary": "Từ khóa đang tăng vọt trên Google Trends VN (có thể đánh ngách app ăn trend / tool tra cứu nhanh): hieuthuhai (200+)",
      "url": "https://trends.google.com/trending?geo=VN",
      "engagement_score": 70.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "matched_tech_trends": [
          "hieuthuhai (200+)"
        ],
        "top_trends": [
          "đàm vĩnh hưng (500+)",
          "vietjet (500+)",
          "galaxy (100+)",
          "tử vi 12 con giáp (100+)",
          "lotte (200+)",
          "philippines (100+)",
          "giảng viên (200+)",
          "toki thành thỏ (200+)",
          "hieuthuhai (200+)",
          "konsa (200+)"
        ]
      }
    },
    {
      "id": "2bd21e1eb54401f6c63a",
      "source_bot": "pain_hunter_bot",
      "source_name": "Reddit r/saas",
      "signal_type": "reddit_pain_request",
      "market": "US",
      "platform_hint": "Web",
      "title": "[r/saas] Im tired of screenshoting chats",
      "summary": "Subreddit r/saas (2 pts, 3 bình luận). Tín hiệu khớp: tired of, i built. Nội dung: Hey! 👋\n\nI built ScrollStitch 📱 because I always found taking long screenshots on iPhone more complicated than it should be.  Especially when i eant to discuss somethin in Reddit with Claude.\n\nSo I wanted to make it ridiculously simple:    \n1. Start a screen recording 🎥    \n2. Scroll through the page    \n3. Come back to ScrollStitch    \n4. Get one clean, long screenshot automatically. ✨\n\nNothing complicated. No manually cropping and stitching screenshots.    \nJust scroll, come back, and your long screenshot is ready. 🚀\n\nhttps://apps.apple.com/no/app/scrollstitch-screenshot-merge/id6800344679?l=nb",
      "url": "https://www.reddit.com/r/SaaS/comments/1yh3v4h/im_tired_of_screenshoting_chats/",
      "engagement_score": 69.2,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "subreddit": "saas",
        "upvotes": 2,
        "comments": 3,
        "matched_signals": [
          "tired of",
          "i built"
        ]
      }
    },
    {
      "id": "984edd82d6dbd080b487",
      "source_bot": "pain_hunter_bot",
      "source_name": "Reddit r/microsaas",
      "signal_type": "reddit_pain_request",
      "market": "US",
      "platform_hint": "Web",
      "title": "[r/microsaas] Spent hours searching for a project idea? I built something to fix that.",
      "summary": "Subreddit r/microsaas (1 pts, 1 bình luận). Tín hiệu khớp: i built. Nội dung: Hey everyone! 👋\n\nI've been building **MANABI**, a platform that helps students and developers find their next project idea without spending hours Googling or asking AI for suggestions.\n\nWhether you're building for a hackathon, learning new technologies, or strengthening your resume, MANABI helps you discover quality project ideas worth building.\n\nYou can also submit your GitHub repo, track your progress, and showcase your work to the community.\n\n🚀 **2,400+ visitors and growing every day!**\n\nopen to sponsorship and collaboration opportunities. Feel free to DM\n\nLINK IN COMMENT",
      "url": "https://www.reddit.com/r/microsaas/comments/1yh2zv5/spent_hours_searching_for_a_project_idea_i_built/",
      "engagement_score": 67.2,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "subreddit": "microsaas",
        "upvotes": 1,
        "comments": 1,
        "matched_signals": [
          "i built"
        ]
      }
    },
    {
      "id": "e3e58afbc6577b1848a4",
      "source_bot": "pain_hunter_bot",
      "source_name": "Reddit r/microsaas",
      "signal_type": "reddit_pain_request",
      "market": "US",
      "platform_hint": "WebApp",
      "title": "[r/microsaas] Built a micro SaaS for social media marketing around 4 pillars (Create, Organize, Plan, Pilot) – looking for feedback",
      "summary": "Subreddit r/microsaas (0 pts, 1 bình luận). Tín hiệu khớp: built a, i built. Nội dung: I'm a solo founder and I built ContentPilot AI after seeing how scattered small-business marketing gets: content creation in one app, files somewhere else, planning in a calendar, clients in a spreadsheet.\n\n  \nSo I structured the product around 4 pillars: Create (AI content studio), Organize (central content library), Plan (editorial calendar and campaigns) and Pilot (client and prospect tracking). It has a free plan and is live at contentpilotai.eu.\n\n  \nThe video is in French. I'd love honest feedback on the positioning and the landing page: does the 4-pillar pitch make sense to you?",
      "url": "https://www.reddit.com/r/microsaas/comments/1yh4gev/built_a_micro_saas_for_social_media_marketing/",
      "engagement_score": 66.8,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "subreddit": "microsaas",
        "upvotes": 0,
        "comments": 1,
        "matched_signals": [
          "built a",
          "i built"
        ]
      }
    },
    {
      "id": "d46a389ce14528e70da5",
      "source_bot": "pain_hunter_bot",
      "source_name": "Reddit r/microsaas",
      "signal_type": "reddit_pain_request",
      "market": "US",
      "platform_hint": "Web",
      "title": "[r/microsaas] I screened 558 startups and sent the wrong kind of outreach. Here's what the data said instead.",
      "summary": "Subreddit r/microsaas (1 pts, 0 bình luận). Tín hiệu khớp: frustrated with, built a. Nội dung: I spent weeks doing what most solo founders do: built a list, sent outreach, automated the follow-ups. Then I stopped and actually read the research on how founders get first customers, and compared it with my own sent folder. They agreed with each other, and not with what I was doing.\n\nA few things that held up in both:\n\n* In Supabase's State of Startups survey (about 2,000 founders), 56% got their first customers through their personal network. Hacker News and Product Hunt combined were 6%.\n* Hand-picked lists under 50 people, chosen because each person had shown the exact problem, got 14–58% reply rates across the cases I tracked, and every one of those founders landed a paying customer. Scraped lists over 300 got 1–1.6% replies and no first customers I could trace.\n* My own numbers matched: 26 automated follow-ups produced exactly one human reply, a complaint. Every worthwhile reply I have ever had (3 of them) came from a first message to a named person. Role inboxes: 0 for 11.\n\nSo I changed the approach. No sequences, no blasts. I look for people publicly describing the problem, including people frustrated with a competitor, and I lead with something free and immediately usefu",
      "url": "https://www.reddit.com/r/microsaas/comments/1yh1woc/i_screened_558_startups_and_sent_the_wrong_kind/",
      "engagement_score": 66.4,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "subreddit": "microsaas",
        "upvotes": 1,
        "comments": 0,
        "matched_signals": [
          "frustrated with",
          "built a"
        ]
      }
    },
    {
      "id": "e79b911abd500c86fc03",
      "source_bot": "pain_hunter_bot",
      "source_name": "Reddit r/selfhosted",
      "signal_type": "reddit_pain_request",
      "market": "US",
      "platform_hint": "Web",
      "title": "[r/selfhosted] Why Huly.io open source project management tool closed down?",
      "summary": "Subreddit r/selfhosted (1 pts, 0 bình luận). Tín hiệu khớp: open source. Nội dung: I mean it looked way promising that we could self host a complete system with Slack, Jira, Notes, Meeting, etc in 1 app. And we could also use the hosted solution without paying per user pricing and only paying for storage. But when i was checking today, it closed down it's operations completely and development is frozen. In this AI era, it was perfect to make a push over the big giants.",
      "url": "https://www.reddit.com/r/selfhosted/comments/1yh8oib/why_hulyio_open_source_project_management_tool/",
      "engagement_score": 66.4,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "subreddit": "selfhosted",
        "upvotes": 1,
        "comments": 0,
        "matched_signals": [
          "open source"
        ]
      }
    },
    {
      "id": "635d7818e421b75b6474",
      "source_bot": "launch_wrapper_bot",
      "source_name": "Dev.to #android",
      "signal_type": "devto_indie_launch",
      "market": "US",
      "platform_hint": "Android",
      "title": "[Dev.to 20♥] How to Add Crash Reporting and Session Replay to a React Native App",
      "summary": "Bài viết indie dev trên Dev.to (#android, 20 reactions): A user opens a note, starts typing, and the app closes. When they reopen it, the text they typed is...",
      "url": "https://dev.to/studio1hq/how-to-add-crash-reporting-and-session-replay-to-a-react-native-app-bgh",
      "engagement_score": 66.0,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "tag": "android",
        "reactions": 20
      }
    },
    {
      "id": "1d1ce1a0ca1a4c65c93f",
      "source_bot": "launch_wrapper_bot",
      "source_name": "Dev.to #android",
      "signal_type": "devto_indie_launch",
      "market": "US",
      "platform_hint": "Android",
      "title": "[Dev.to 7♥] Fieldline: Launch Your Own Field Service App, With a Scheduler That Plans the Week",
      "summary": "Bài viết indie dev trên Dev.to (#android, 7 reactions): Fieldline is a complete field service app and server you can generate from the Initializr: technicians follow their day on a map, dispatchers drag work on a Gantt chart, an optimizer plans and repairs the week around skills, hours and travel, and an",
      "url": "https://dev.to/codenameone/fieldline-launch-your-own-field-service-app-with-a-scheduler-that-plans-the-week-1faj",
      "engagement_score": 60.8,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "tag": "android",
        "reactions": 7
      }
    },
    {
      "id": "a85e162decc2cd34e850",
      "source_bot": "launch_wrapper_bot",
      "source_name": "Dev.to #android",
      "signal_type": "devto_indie_launch",
      "market": "US",
      "platform_hint": "Android",
      "title": "[Dev.to 7♥] Run an LLM and Whisper on the Phone, With No Server Bill",
      "summary": "Bài viết indie dev trên Dev.to (#android, 7 reactions): LlmClient.local runs any instruction-tuned GGUF model on Android and iOS through llama.cpp, with the same chat, streaming, embedding and JSON API as the cloud clients. The whisper cn1lib transcribes speech offline. Both are linked only into apps that",
      "url": "https://dev.to/codenameone/run-an-llm-and-whisper-on-the-phone-with-no-server-bill-d2m",
      "engagement_score": 60.8,
      "collected_at": "2026-12-10T04:39:51Z",
      "analyzed": 1,
      "metadata": {
        "tag": "android",
        "reactions": 7
      }
    }
  ],
  "runs": [
    {
      "id": 2,
      "run_date": "2026-12-10T04:48:26Z",
      "bots_run": "store,pain,launch,radar",
      "signals_fetched": 83,
      "signals_new": 14,
      "ideas_created": 11,
      "status": "ok",
      "notes": ""
    },
    {
      "id": 1,
      "run_date": "2026-12-10T04:42:19Z",
      "bots_run": "store,pain,launch,radar",
      "signals_fetched": 75,
      "signals_new": 75,
      "ideas_created": 19,
      "status": "ok",
      "notes": ""
    }
  ]
};
