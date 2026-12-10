"""Central configuration for IdeaRadar v3 — Goldilocks ('Vùng Vàng') High-Demand & Winnable Android + WebApp Hunter."""

from __future__ import annotations

import os
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
REPORTS_DIR = BASE_DIR / "reports"
DOCS_DIR = BASE_DIR / "docs"
DB_PATH = DATA_DIR / "ideas.db"

DATA_DIR.mkdir(parents=True, exist_ok=True)
REPORTS_DIR.mkdir(parents=True, exist_ok=True)
DOCS_DIR.mkdir(parents=True, exist_ok=True)

USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)

# Gemini model cascade (tested Free Tier 200 OK models first)
GEMINI_MODELS = [
    "gemini-3.5-flash",
    "gemini-3.1-flash-lite",
    "gemini-3.5-flash-lite",
    "gemini-3-flash-preview",
]

# Local non-conflicting Gemini keys (avoids key_11/key_12/key_13 reserved for other projects)
LOCAL_GEMINI_KEY_IDS = ["key_10", "key_02", "key_09", "key_01"]


def get_gemini_api_key() -> str | None:
    env_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
    if os.getenv("GITHUB_ACTIONS") == "true" and env_key:
        return env_key.strip()

    scripts_dir = Path.home() / ".gemini" / "config" / "skills" / "gemini-api-keys" / "scripts"
    if scripts_dir.exists():
        if str(scripts_dir) not in sys.path:
            sys.path.insert(0, str(scripts_dir))
        try:
            from gemini_keys import get_key  # type: ignore

            for key_id in LOCAL_GEMINI_KEY_IDS:
                val = get_key(key_id)
                if val:
                    return val.strip()
        except Exception:
            pass

    return env_key.strip() if env_key else None


def get_github_token() -> str | None:
    env_tok = os.getenv("GH_TOKEN") or os.getenv("GITHUB_TOKEN")
    if env_tok:
        return env_tok.strip()

    scripts_dir = Path.home() / ".gemini" / "config" / "skills" / "github" / "scripts"
    if scripts_dir.exists():
        if str(scripts_dir) not in sys.path:
            sys.path.insert(0, str(scripts_dir))
        try:
            from gh_token import get_token  # type: ignore

            tok = get_token("lehunghup6_pat_1")
            if tok:
                return tok.strip()
        except Exception:
            pass
    return None


# ---------------------------------------------------------------------------
# Goldilocks ('Vùng Vàng') Thresholds — Rejects BOTH Ghost Towns AND Red Oceans!
# ---------------------------------------------------------------------------
MIN_NICHE_TOP3_INSTALLS = 180_000       # Below 180K total across Top 3 = Ghost Town (too few users!)
MAX_HEALTHY_GIANT_INSTALLS = 25_000_000 # >= 2 healthy giants above 25M with no young breakout = Red Ocean
YOUNG_APP_MAX_AGE_MONTHS = 20.0         # Released within last ~1.5 years (2025-2026)
YOUNG_APP_MIN_INSTALLS = 80_000         # Already hit >= 80K installs -> PROVEN Rising Breakout!
ABANDONED_MONTHS_THRESHOLD = 12.0       # >= 12 months untouched while holding >= 100K installs
IOS_MIN_PROVEN_RATINGS = 500            # Real iTunes Lookup userRatingCount gate (kills fake 3-rating VN charts!)
IOS_BREAKOUT_MAX_MONTHS = 6.0           # Unless brand-new (< 6 months old) with >= 100 ratings
IOS_BREAKOUT_MIN_RATINGS = 100

APPLE_RSS_FEEDS = [
    ("US", "top-paid", "https://itunes.apple.com/us/rss/toppaidapplications/limit=65/json"),
    ("US", "top-free", "https://itunes.apple.com/us/rss/topfreeapplications/limit=65/json"),
    ("VN", "top-paid", "https://itunes.apple.com/vn/rss/toppaidapplications/limit=60/json"),
    ("VN", "top-free", "https://itunes.apple.com/vn/rss/topfreeapplications/limit=60/json"),
]

SKIP_APP_KEYWORDS = {
    "tiktok", "facebook", "instagram", "whatsapp", "messenger", "telegram", "zalo",
    "youtube", "netflix", "spotify", "snapchat", "threads", "shopee", "lazada",
    "grab", "momo", "vcb", "techcombank", "mb bank", "bidv", "vietinbank", "tpbank",
    "vpbank", "acb", "agribank", "vneid", "chatgpt", "openai", "claude", "gemini",
    "google", "gmail", "chrome", "microsoft", "roblox", "minecraft", "pubg",
    "free fire", "lien quan", "genshin", "candy crush", "temu", "shein", "amazon",
    "uber", "capcut", "canva", "binance", "coinbase", "paypal", "cash app", "venmo",
    "discord", "reddit", "pinterest", "linkedin", "twitter", "zoom", "teams",
    "duolingo", "tinder", "bumble", "be", "xanh sm", "vssid", "etax",
    "shadowrocket", "quantumult", "stash", "surge", "clash", "clash of clans",
    "stardew", "terraria", "balatro", "geometry dash", "bloons", "plague inc",
}

USEFUL_IOS_GENRES = {
    "Utilities", "Productivity", "Photo & Video", "Health & Fitness", "Finance",
    "Education", "Lifestyle", "Music", "Reference", "Business", "Graphics & Design",
    "Weather", "Navigation", "Food & Drink", "Medical", "Developer Tools", "Sports",
    "Tiện ích", "Năng suất", "Ảnh & Video", "Sức khỏe & Thể hình", "Tài chính",
    "Giáo dục", "Lối sống", "Âm nhạc", "Kinh doanh", "Đồ họa & Thiết kế", "Thể thao",
}

# HIGH-DEMAND REAL-USAGE NICHES (Hundreds of thousands to millions of REAL active users,
# where young 2025-2026 apps are breaking out OR incumbents have <4.0* ratings / heavy paywalls!)
PLAY_STORE_GOLDILOCKS_NICHES = [
    # US / Global High-Volume Utility & Prosumer Niches (10x-15x higher AdMob eCPM & IAP)
    ("US", "en", "us", "screen translator comic game overlay"),
    ("US", "en", "us", "universal tv remote cast screen"),
    ("US", "en", "us", "bluetooth device finder lost earbuds"),
    ("US", "en", "us", "car obd2 scanner diagnostics code"),
    ("US", "en", "us", "gps speedometer hud offline"),
    ("US", "en", "us", "decibel sound meter noise detector"),
    ("US", "en", "us", "watermark object remover photo eraser"),
    ("US", "en", "us", "passport id photo maker print"),
    ("US", "en", "us", "video to mp3 audio extractor compressor"),
    ("US", "en", "us", "invoice receipt maker small business"),
    ("US", "en", "us", "pill reminder medication tracker"),
    ("US", "en", "us", "teleprompter floating video script"),
    ("US", "en", "us", "wifi analyzer signal strength scanner"),
    ("US", "en", "us", "shift work calendar hourly wage"),
    ("US", "en", "us", "mileage tracker business expense"),
    ("US", "en", "us", "pdf sign fill form compress offline"),
    ("US", "en", "us", "duplicate photo contact cleaner"),
    ("US", "en", "us", "receipt scanner expense tracker"),
    # Vietnam High-Volume Daily/Shop/Driver/Utility Niches (Proven 200K - 5M real user demand!)
    ("VN", "vi", "vn", "đọc thông báo chuyển khoản ngân hàng giọng nói"),
    ("VN", "vi", "vn", "tra cứu phạt nguội biển số xe ô tô xe máy"),
    ("VN", "vi", "vn", "quản lý phòng trọ nhà trọ tính điện nước"),
    ("VN", "vi", "vn", "tạo hóa đơn in bill bluetooth bán hàng"),
    ("VN", "vi", "vn", "dịch màn hình chơi game đọc truyện"),
    ("VN", "vi", "vn", "tạo ảnh thẻ 3x4 4x6 nền xanh tại nhà"),
    ("VN", "vi", "vn", "điều khiển tivi điều hòa hồng ngoại"),
    ("VN", "vi", "vn", "ôn thi bằng lái xe máy ô tô 600 câu"),
    ("VN", "vi", "vn", "chấm công tính lương tăng ca công nhân"),
    ("VN", "vi", "vn", "tính vật liệu xây dựng gạch sắt thép bê tông"),
    ("VN", "vi", "vn", "xóa vật thể tách nền ảnh miễn phí"),
    ("VN", "vi", "vn", "quản lý thu chi bán hàng tạp hóa"),
]

PAIN_REVIEW_TERMS = [
    "ad", "ads", "paywall", "subscription", "expensive", "offline", "login",
    "export", "crash", "bug", "android 14", "android 15", "android 16", "outdated",
    "abandoned", "stopped working", "won't open", "doesn't work", "missing", "wish",
    "need", "greedy", "limit", "backup", "sync", "scam", "weekly", "charge",
    "quảng cáo", "thu phí", "đắt", "bắt đăng nhập", "mất dữ liệu", "lỗi", "văng",
    "không mở được", "lâu rồi không cập nhật", "ngoại tuyến", "offline", "xuất file",
    "pdf", "excel", "zalo", "thiếu", "ước gì", "cũ quá", "lag", "chậm",
]

# ---------------------------------------------------------------------------
# Bot 2: PainHunterBot — High-Traction App Requests & Automation Workarounds
# ---------------------------------------------------------------------------
REDDIT_SUBREDDITS = [
    ("androidapps", "Android", True),
    ("somebodymakethis", "Both", False),
    ("appideas", "Both", False),
    ("tasker", "Android", False),
    ("automateuser", "Android", False),
    ("shortcuts", "iOS->Android Port", False),
    ("selfhosted", "Web", False),
    ("microsaas", "Web", False),
]

STRICT_REQUEST_PHRASES = [
    "looking for", "is there an app", "any app", "does anyone know", "recommend an app",
    "request", "help me find", "why is there no", "why doesn't", "wish there was",
    "cannot find", "can't find", "need an app", "want an app", "alternative to",
    "without subscription", "no subscription", "does an app exist", "searching for an app",
]

SELF_PROMO_PHRASES = [
    "[dev]", "i built", "i made", "i created", "my new app", "just launched",
    "promo code", "giveaway", "free codes", "check out my app", "released my",
]

PAIN_INTENT_PATTERNS = [
    "looking for", "is there an app", "any app that", "recommend an app",
    "alternative to", "wish there was", "someone make", "somebody make",
    "why is there no", "why doesn't", "willing to pay", "would pay for",
    "without subscription", "no subscription", "one-time", "offline",
    "automate", "automatically", "trigger", "notification", "widget",
    "shortcut", "tasker", "workaround", "can't find", "cannot find",
    "missing", "companion app", "mobile client", "android",
]

HN_SEARCH_QUERIES = [
    ("Ask HN missing tool", "tags=ask_hn&query=wish+OR+missing+OR+tool+OR+boring+OR+automate"),
    ("Show HN offline/local-first", "tags=show_hn&query=local-first+OR+offline+OR+android+OR+self-hosted"),
    ("Show HN niche web utility", "tags=show_hn&query=calculator+OR+converter+OR+tracker+OR+extension+OR+workflow"),
]

# ---------------------------------------------------------------------------
# Bot 3: LaunchWrapperBot — High-Star Unwrapped GitHub Tools (>100*) & PH Launches
# ---------------------------------------------------------------------------
GITHUB_SEARCH_QUERIES = [
    ("CLI/Media/OCR tools (>100★)", "cli+OR+tool+OR+converter+OR+downloader+OR+ocr+OR+transcription+stars:>100"),
    ("Self-hosted missing Mobile App (>100★)", "self-hosted+OR+local-first+OR+homelab+stars:>100"),
    ("On-device AI / Audio / Video (>100★)", "whisper+OR+ollama+OR+llama+OR+ffmpeg+OR+pdf+tool+stars:>100"),
    ("Fast-growing Android Utility (>40★)", "android+OR+kotlin+OR+flutter+utility+OR+offline+stars:>40"),
]

# ---------------------------------------------------------------------------
# Bot 4: DemandRadarBot — High-Volume Daily Utility Search Demand (US + VN)
# ---------------------------------------------------------------------------
AUTOCOMPLETE_SEEDS = [
    ("US", "en", "best free android app for "),
    ("US", "en", "app to automatically "),
    ("US", "en", "android alternative to "),
    ("US", "en", "offline android app for "),
    ("US", "en", "free online tool to "),
    ("US", "en", "is there an app that "),
    ("VN", "vi", "app đọc thông báo "),
    ("VN", "vi", "app tra cứu "),
    ("VN", "vi", "ứng dụng quản lý "),
    ("VN", "vi", "app dịch màn hình "),
    ("VN", "vi", "app tạo ảnh "),
    ("VN", "vi", "web công cụ miễn phí "),
]

TRENDS_FEEDS = [
    ("US", "https://trends.google.com/trending/rss?geo=US"),
    ("VN", "https://trends.google.com/trending/rss?geo=VN"),
]
