"""Central configuration for the Android & WebApp Idea Hunter Bot Suite."""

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
    """Resolve Gemini API key from env (GitHub Actions) or local global key store."""
    env_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
    # On local machine, prefer dedicated non-conflicting key_10 unless running in CI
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
    """Resolve GitHub token from env (GitHub Actions) or local global GitHub skill."""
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
# Bot 1: StoreCloneBot settings (App Store US+VN & Play Store 1-3★ Review Miner)
# ---------------------------------------------------------------------------
APPLE_RSS_FEEDS = [
    ("US", "top-paid", "https://itunes.apple.com/us/rss/toppaidapplications/limit=40/json"),
    ("US", "top-free", "https://itunes.apple.com/us/rss/topfreeapplications/limit=40/json"),
    ("VN", "top-paid", "https://itunes.apple.com/vn/rss/toppaidapplications/limit=35/json"),
    ("VN", "top-free", "https://itunes.apple.com/vn/rss/topfreeapplications/limit=35/json"),
]

# Skip giant social/banking/game monopolies when looking for solo-dev cloneable utilities
SKIP_APP_KEYWORDS = {
    "tiktok", "facebook", "instagram", "whatsapp", "messenger", "telegram", "zalo",
    "youtube", "netflix", "spotify", "snapchat", "threads", "shopee", "lazada",
    "grab", "momo", "vcb", "techcombank", "mb bank", "bidv", "vietinbank", "tpbank",
    "vpbank", "acb", "agribank", "vneid", "chatgpt", "openai", "google", "gmail",
    "chrome", "microsoft", "roblox", "minecraft", "pubg", "free fire", "lien quan",
    "genshin", "candy crush", "temu", "shein", "amazon", "uber", "capcut", "canva",
    "binance", "coinbase", "paypal", "cash app", "venmo", "discord", "reddit",
    "pinterest", "linkedin", "x", "twitter", "zoom", "teams", "duolingo", "tinder",
    "bumble", "be", "xanh sm", "vssID", "etax",
}

USEFUL_IOS_GENRES = {
    "Utilities", "Productivity", "Photo & Video", "Health & Fitness", "Finance",
    "Education", "Lifestyle", "Music", "Reference", "Business", "Graphics & Design",
    "Weather", "Navigation", "Food & Drink", "Medical", "Developer Tools",
    "Tiện ích", "Năng suất", "Ảnh & Video", "Sức khỏe & Thể hình", "Tài chính",
    "Giáo dục", "Lối sống", "Âm nhạc", "Kinh doanh", "Đồ họa & Thiết kế",
}

# Rotating high-monetization Android Utility/Offline search queries (EN + VN)
PLAY_STORE_NICHES = [
    # US / Global high-AdMob / IAP niches
    ("US", "en", "us", "offline pdf scanner no watermark"),
    ("US", "en", "us", "offline expense tracker budget"),
    ("US", "en", "us", "app blocker focus timer"),
    ("US", "en", "us", "voice recorder transcribe offline"),
    ("US", "en", "us", "photo compressor resize batch"),
    ("US", "en", "us", "invoice maker receipt generator"),
    ("US", "en", "us", "qr barcode inventory manager"),
    ("US", "en", "us", "work shift schedule hours tracker"),
    ("US", "en", "us", "habit tracker offline simple"),
    ("US", "en", "us", "audio cutter ringtone mp3 merger"),
    ("US", "en", "us", "duplicate photo cleaner offline"),
    ("US", "en", "us", "pdf merge split compress offline"),
    ("US", "en", "us", "teleprompter video recorder"),
    ("US", "en", "us", "pill reminder medication tracker"),
    ("US", "en", "us", "mileage tracker expense log"),
    # Vietnam high-demand local niches
    ("VN", "vi", "vn", "quản lý chi tiêu cá nhân offline"),
    ("VN", "vi", "vn", "chấm công tính lương tăng ca"),
    ("VN", "vi", "vn", "quản lý bán hàng tạo hóa đơn"),
    ("VN", "vi", "vn", "quét tài liệu pdf miễn phí"),
    ("VN", "vi", "vn", "lịch âm nhắc việc ghi chú"),
    ("VN", "vi", "vn", "nhắc uống thuốc theo dõi huyết áp"),
    ("VN", "vi", "vn", "đếm ngày ôn thi tập trung học"),
    ("VN", "vi", "vn", "nén ảnh ghép ảnh chỉnh kích thước"),
]

# Complaint markers for Play Store 1-3 star review mining
PAIN_REVIEW_TERMS = [
    "ad", "ads", "advertising", "paywall", "subscription", "expensive", "price",
    "offline", "internet", "login", "account", "sign in", "watermark", "export",
    "crash", "bug", "slow", "freeze", "battery", "missing", "wish", "need",
    "used to be", "ruined", "greedy", "limit", "free version", "privacy", "permission",
    "quảng cáo", "thu phí", "đắt", "bắt đăng nhập", "mất dữ liệu", "lỗi", "lag",
    "chậm", "ngoại tuyến", "offline", "xuất file", "pdf", "excel", "thiếu", "ước gì",
]

# ---------------------------------------------------------------------------
# Bot 2: PainHunterBot settings (Reddit via Arctic Shift + Hacker News)
# ---------------------------------------------------------------------------
REDDIT_SUBREDDITS = [
    ("androidapps", "Android"),
    ("somebodymakethis", "Both"),
    ("appideas", "Both"),
    ("sideproject", "Both"),
    ("microsaas", "Web"),
    ("saas", "Web"),
    ("selfhosted", "Web"),
    ("productivity", "Both"),
]

PAIN_INTENT_PATTERNS = [
    "looking for an app",
    "looking for app",
    "is there an app",
    "any app that",
    "recommend an app",
    "alternative to",
    "alternatives to",
    "wish there was",
    "someone make",
    "somebody make",
    "why is there no",
    "willing to pay",
    "would pay for",
    "without subscription",
    "no subscription",
    "one-time payment",
    "offline app",
    "open source",
    "frustrated with",
    "hate how",
    "tired of",
    "switched from",
    "replacement for",
    "request",
    "app idea",
    "built a",
    "i built",
    "i made",
    "free tool",
    "tracker",
    "blocker",
    "scanner",
    "downloader",
    "manager",
    "widget",
    "android",
]

HN_SEARCH_QUERIES = [
    ("Ask HN app/tool wish", "tags=ask_hn&query=app+OR+tool+OR+wish+OR+alternative"),
    ("Show HN Android/mobile", "tags=show_hn&query=android+OR+mobile+OR+offline+OR+local-first"),
    ("Show HN utility web tool", "tags=show_hn&query=webapp+OR+tool+OR+extension+OR+tracker+OR+calculator"),
]

# ---------------------------------------------------------------------------
# Bot 3: LaunchWrapperBot settings (Product Hunt + GitHub + F-Droid + Dev.to)
# ---------------------------------------------------------------------------
GITHUB_SEARCH_QUERIES = [
    ("Android fast-growing", "android+OR+kotlin+OR+jetpack-compose+OR+flutter+stars:>25"),
    ("Offline/Local-first tools", "offline-first+OR+local-first+OR+self-hosted+tool+stars:>40"),
    ("CLI/Python wrapper candidates", "cli+tool+OR+pdf+OR+audio+OR+video+OR+ocr+stars:>80"),
    ("WebApp Micro-SaaS/PWA", "pwa+OR+webapp+OR+micro-saas+OR+utility+stars:>30"),
]

# ---------------------------------------------------------------------------
# Bot 4: DemandRadarBot settings (Google Autocomplete + Google Trends)
# ---------------------------------------------------------------------------
AUTOCOMPLETE_SEEDS = [
    # Global Android utility & pain searches
    ("US", "en", "best android app for "),
    ("US", "en", "offline android app for "),
    ("US", "en", "free android app without ads "),
    ("US", "en", "android alternative to "),
    ("US", "en", "free online tool to "),
    ("US", "en", "simple tracker app for "),
    # Vietnam Android & Web utility searches
    ("VN", "vi", "app android giúp "),
    ("VN", "vi", "ứng dụng điện thoại giúp "),
    ("VN", "vi", "app offline miễn phí "),
    ("VN", "vi", "phần mềm quản lý trên điện thoại "),
    ("VN", "vi", "web công cụ miễn phí "),
    ("VN", "vi", "app tính "),
]

TRENDS_FEEDS = [
    ("US", "https://trends.google.com/trending/rss?geo=US"),
    ("VN", "https://trends.google.com/trending/rss?geo=VN"),
]
