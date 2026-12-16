"""Central configuration for IdeaRadar v4 — Top-6 Wall-Killer (Android) + Chrome Extension & WebApp SEO Hunter."""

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

GEMINI_MODELS = [
    "gemini-3.1-flash-lite",
    "gemini-3.5-flash",
    "gemini-3.5-flash-lite",
    "gemini-3-flash-preview",
]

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
# v4 TOP-6 SCREEN-1 WALL-KILLER THRESHOLDS
# ---------------------------------------------------------------------------
# If >= 3 of Top 6 results on the SHORT HEAD KEYWORD have >=4.5* AND >=50K installs (updated <15m) -> LOCKED WALL!
WALL_MIN_RATING = 4.5
WALL_MIN_INSTALLS = 50_000
WALL_MAX_UPDATED_MONTHS = 15.0
LOCKED_WALL_COUNT = 3

MIN_TOP6_DEMAND_VN = 180_000
MIN_TOP6_DEMAND_US = 300_000
YOUNG_APP_MAX_AGE_MONTHS = 20.0
YOUNG_APP_MIN_INSTALLS = 80_000
ABANDONED_MONTHS_THRESHOLD = 12.0

IOS_MIN_PROVEN_RATINGS = 500
IOS_BREAKOUT_MAX_MONTHS = 6.0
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

# Format: (market, lang, country, SHORT_HEAD_KEYWORD_FOR_WALL_CHECK)
# Bot 1 tests Top 6 of SHORT_HEAD_KEYWORD directly — any keyword with >=3/6 apps >=4.5* is AUTO-KILLED!
PLAY_STORE_HEAD_KEYWORDS = [
    # Vietnam Head Keywords (real 2-3 word queries users actually type on CH Play!)
    ("VN", "vi", "vn", "dịch màn hình"),
    ("VN", "vi", "vn", "tra cứu phạt nguội"),
    ("VN", "vi", "vn", "tính lương tăng ca"),
    ("VN", "vi", "vn", "in bill bluetooth"),
    ("VN", "vi", "vn", "đọc chuyển khoản"),
    ("VN", "vi", "vn", "quản lý phòng trọ"),
    ("VN", "vi", "vn", "điều khiển điều hòa"),
    ("VN", "vi", "vn", "tính vật liệu xây dựng"),
    ("VN", "vi", "vn", "quản lý bán hàng"),
    ("VN", "vi", "vn", "xem camera ip"),
    ("VN", "vi", "vn", "chấm công"),
    ("VN", "vi", "vn", "lịch cắt điện"),
    # US / Global Head Keywords (short 2-3 word real queries!)
    ("US", "en", "us", "screen translator"),
    ("US", "en", "us", "obd2 scanner"),
    ("US", "en", "us", "bluetooth finder"),
    ("US", "en", "us", "wifi analyzer"),
    ("US", "en", "us", "decibel meter"),
    ("US", "en", "us", "tv remote"),
    ("US", "en", "us", "shift schedule"),
    ("US", "en", "us", "mileage tracker"),
    ("US", "en", "us", "teleprompter"),
    ("US", "en", "us", "receipt maker"),
    ("US", "en", "us", "pill reminder"),
    ("US", "en", "us", "speedometer hud"),
    ("US", "en", "us", "audio extractor"),
    ("US", "en", "us", "wishlist app"),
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
# Bot 2: PainHunterBot — Missing-App Requests & Automation Hacks
# ---------------------------------------------------------------------------
REDDIT_SUBREDDITS = [
    ("androidapps", "Android", True),
    ("somebodymakethis", "Both", False),
    ("appideas", "Both", False),
    ("tasker", "Android", False),
    ("automateuser", "Android", False),
    ("shortcuts", "iOS->Android Port", False),
    ("chrome_extensions", "Chrome Extension", False),
    ("selfhosted", "WebApp / PWA", False),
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
    "looking for", "is there an app", "is there an extension", "any app that",
    "recommend", "alternative to", "wish there was", "someone make", "somebody make",
    "why is there no", "why doesn't", "willing to pay", "would pay for",
    "without subscription", "no subscription", "one-time", "offline",
    "automate", "automatically", "trigger", "notification", "widget",
    "shortcut", "tasker", "workaround", "can't find", "cannot find",
    "missing", "companion app", "mobile client", "extension", "android",
]

HN_SEARCH_QUERIES = [
    ("Ask HN missing tool", "tags=ask_hn&query=wish+OR+missing+OR+tool+OR+boring+OR+automate"),
    ("Show HN offline/local-first", "tags=show_hn&query=local-first+OR+offline+OR+android+OR+self-hosted"),
    ("Show HN browser/web utility", "tags=show_hn&query=extension+OR+calculator+OR+converter+OR+tracker+OR+workflow"),
]

# ---------------------------------------------------------------------------
# Bot 3: LaunchWrapperBot — Unwrapped GitHub Tools (>100*) & PH Launches
# ---------------------------------------------------------------------------
GITHUB_SEARCH_QUERIES = [
    ("CLI/Media/OCR tools (>100★)", "cli+OR+tool+OR+converter+OR+downloader+OR+ocr+OR+transcription+stars:>100"),
    ("Self-hosted missing Mobile App (>100★)", "self-hosted+OR+local-first+OR+homelab+stars:>100"),
    ("On-device AI / Audio / Video (>100★)", "whisper+OR+ollama+OR+llama+OR+ffmpeg+OR+pdf+tool+stars:>100"),
    ("Browser Extension / Web Utility (>40★)", "chrome-extension+OR+browser-extension+OR+web-tool+stars:>40"),
]

# ---------------------------------------------------------------------------
# Bot 4: DemandRadarBot — High-Volume Search Demand (US + VN)
# ---------------------------------------------------------------------------
AUTOCOMPLETE_SEEDS = [
    ("US", "en", "chrome extension to "),
    ("US", "en", "free online tool to "),
    ("US", "en", "free online calculator for "),
    ("US", "en", "is there an app that "),
    ("US", "en", "android alternative to "),
    ("VN", "vi", "web tính "),
    ("VN", "vi", "công cụ online "),
    ("VN", "vi", "tra cứu "),
    ("VN", "vi", "app đọc thông báo "),
    ("VN", "vi", "app dịch màn hình "),
    ("VN", "vi", "phần mềm quản lý "),
]

TRENDS_FEEDS = [
    ("US", "https://trends.google.com/trending/rss?geo=US"),
    ("VN", "https://trends.google.com/trending/rss?geo=VN"),
]

# ---------------------------------------------------------------------------
# Bot 5: WebExtBot — Chrome Web Store Broken-Wall Niches (No Play Store 4.8* Walls!)
# ---------------------------------------------------------------------------
CHROME_STORE_NICHES = [
    # Vietnam E-commerce / Social / Daily Workflow Extensions
    ("VN", "shopee"),
    ("VN", "tiktok shop"),
    ("VN", "lazada"),
    ("VN", "zalo"),
    ("VN", "facebook video downloader"),
    ("VN", "facebook export"),
    # Global High-Demand SaaS/Productivity/Creator Extensions
    ("US", "youtube transcript"),
    ("US", "google sheets export"),
    ("US", "table to csv excel"),
    ("US", "chatgpt export pdf"),
    ("US", "linkedin scraper export"),
    ("US", "amazon price tracker"),
    ("US", "bulk image downloader"),
    ("US", "video speed controller"),
    ("US", "subtitle translator"),
    ("US", "screenshot full page"),
]
