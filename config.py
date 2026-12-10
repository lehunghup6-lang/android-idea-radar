"""Central configuration for IdeaRadar v2 — Blue Ocean & Low-Competition Android + WebApp Hunter."""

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
# Bot 1: StoreCloneBot v2 — Strict iOS-Only Exclusives & Abandoned/Micro-Niche Play Miner
# ---------------------------------------------------------------------------
# Dig deeper (limit=65) past mainstream mega-apps into indie paid/rising utility gems
APPLE_RSS_FEEDS = [
    ("US", "top-paid", "https://itunes.apple.com/us/rss/toppaidapplications/limit=65/json"),
    ("US", "top-free", "https://itunes.apple.com/us/rss/topfreeapplications/limit=65/json"),
    ("VN", "top-paid", "https://itunes.apple.com/vn/rss/toppaidapplications/limit=60/json"),
    ("VN", "top-free", "https://itunes.apple.com/vn/rss/topfreeapplications/limit=60/json"),
]

# Skip giant brands, games, and red-ocean mega-apps
SKIP_APP_KEYWORDS = {
    "tiktok", "facebook", "instagram", "whatsapp", "messenger", "telegram", "zalo",
    "youtube", "netflix", "spotify", "snapchat", "threads", "shopee", "lazada",
    "grab", "momo", "vcb", "techcombank", "mb bank", "bidv", "vietinbank", "tpbank",
    "vpbank", "acb", "agribank", "vneid", "chatgpt", "openai", "claude", "gemini",
    "google", "gmail", "chrome", "microsoft", "roblox", "minecraft", "pubg",
    "free fire", "lien quan", "genshin", "candy crush", "temu", "shein", "amazon",
    "uber", "capcut", "canva", "binance", "coinbase", "paypal", "cash app", "venmo",
    "discord", "reddit", "pinterest", "linkedin", "twitter", "zoom", "teams",
    "duolingo", "tinder", "bumble", "be", "xanh sm", "vssid", "etax", "camscanner",
    "adobe", "money lover", "notion", "evernote", "todoist", "goodnotes", "notability",
    "shadowrocket", "quantumult", "stash", "surge", "clash", "vpn", "clash of clans",
    "stardew", "terraria", "balatro", "geometry dash", "bloons", "plague inc",
}

USEFUL_IOS_GENRES = {
    "Utilities", "Productivity", "Photo & Video", "Health & Fitness", "Finance",
    "Education", "Lifestyle", "Music", "Reference", "Business", "Graphics & Design",
    "Weather", "Navigation", "Food & Drink", "Medical", "Developer Tools", "Sports",
    "Tiện ích", "Năng suất", "Ảnh & Video", "Sức khỏe & Thể hình", "Tài chính",
    "Giáo dục", "Lối sống", "Âm nhạc", "Kinh doanh", "Đồ họa & Thiết kế", "Thể thao",
}

# BLUE OCEAN Micro-Niches (Trade, Hobbyist, Local VN Shop/Worker, Single-Purpose Utilities)
# Deliberately EXCLUDES saturated red-ocean categories (generic PDF scanner, generic expense tracker, generic voice recorder)
PLAY_STORE_MICRO_NICHES = [
    # US / Global High-Willingness-to-Pay Micro-Niches
    ("US", "en", "us", "aquarium water parameter tracker"),
    ("US", "en", "us", "woodworking cut list board foot calculator"),
    ("US", "en", "us", "concrete brick tile construction calculator"),
    ("US", "en", "us", "knitting crochet row counter pattern"),
    ("US", "en", "us", "sourdough bread hydration baking timer"),
    ("US", "en", "us", "fishing tide solunar logbook offline"),
    ("US", "en", "us", "home inventory insurance photo log"),
    ("US", "en", "us", "pet medication vet vaccine log offline"),
    ("US", "en", "us", "lawn care fertilizer mowing log"),
    ("US", "en", "us", "vinyl record comic collection barcode catalog"),
    ("US", "en", "us", "contractor estimate job quote invoice offline"),
    ("US", "en", "us", "car maintenance fuel service logbook offline"),
    ("US", "en", "us", "pickleball tournament bracket scoreboard"),
    ("US", "en", "us", "blood pressure glucose log export pdf"),
    ("US", "en", "us", "camping rv packing checklist offline"),
    ("US", "en", "us", "beekeeper hive inspection logbook"),
    # Vietnam Hyper-Niches (huge real local demand, weak/outdated Play Store apps)
    ("VN", "vi", "vn", "tính vật liệu xây dựng gạch cát xi măng"),
    ("VN", "vi", "vn", "quản lý phòng trọ tính tiền điện nước"),
    ("VN", "vi", "vn", "đọc thông báo chuyển khoản ngân hàng giọng nói"),
    ("VN", "vi", "vn", "quản lý lịch hẹn khách tiệm nail tóc spa"),
    ("VN", "vi", "vn", "sổ bảo dưỡng xe máy thay nhớt xăng"),
    ("VN", "vi", "vn", "tính điểm pickleball cầu lông chia tiền sân"),
    ("VN", "vi", "vn", "chụp ảnh thẻ 3x4 4x6 nền xanh tại nhà"),
    ("VN", "vi", "vn", "sổ tiêm phòng chăm sóc thú cưng chó mèo"),
    ("VN", "vi", "vn", "chăm sóc cây cảnh tưới nước lan bonsai"),
    ("VN", "vi", "vn", "sổ ghi nợ thu chi tiệm tạp hóa offline"),
    ("VN", "vi", "vn", "lịch trực ca kíp điều dưỡng bảo vệ"),
    ("VN", "vi", "vn", "tính lãi suất vay mua nhà trả góp"),
]

# Saturated mega-categories to reject/penalize unless ultra-specialized
RED_OCEAN_MAX_TOP_INSTALLS = 5_000_000  # Skip niches dominated by 5M+ healthy apps
ABANDONED_MONTHS_THRESHOLD = 15         # Apps untouched for >= 15 months = Abandoned Goldmine!

PAIN_REVIEW_TERMS = [
    "ad", "ads", "paywall", "subscription", "expensive", "offline", "login",
    "export", "crash", "bug", "android 14", "android 15", "android 16", "outdated",
    "abandoned", "stopped working", "won't open", "doesn't work", "missing", "wish",
    "need", "greedy", "limit", "backup", "sync",
    "quảng cáo", "thu phí", "đắt", "bắt đăng nhập", "mất dữ liệu", "lỗi", "văng",
    "không mở được", "lâu rồi không cập nhật", "ngoại tuyến", "offline", "xuất file",
    "pdf", "excel", "zalo", "thiếu", "ước gì", "cũ quá",
]

# ---------------------------------------------------------------------------
# Bot 2: PainHunterBot v2 — Zero-to-One App Requests & Automation Hack Subreddits
# ---------------------------------------------------------------------------
REDDIT_SUBREDDITS = [
    ("somebodymakethis", "Both", False),   # People explicitly asking for an app that doesn't exist
    ("appideas", "Both", False),           # Raw missing app ideas
    ("androidapps", "Android", True),      # STRICT request-only mode (skip promo posts!)
    ("tasker", "Android", False),          # People hacking Tasker scripts because NO standalone app exists!
    ("automateuser", "Android", False),    # Android automation workarounds = missing app ideas!
    ("shortcuts", "iOS->Android Port", False),  # Popular iOS Shortcuts missing on Android!
    ("selfhosted", "Web", False),          # Self-hosted tools often missing an Android companion app
    ("microsaas", "Web", False),           # Niche micro-SaaS problems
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
    "automate", "automatically", "trigger", "when i receive", "every time",
    "notification", "widget", "shortcut", "tasker", "script", "workaround",
    "can't find", "cannot find", "missing", "companion app", "mobile client",
    "android",
]

HN_SEARCH_QUERIES = [
    ("Ask HN missing tool", "tags=ask_hn&query=wish+OR+missing+OR+tool+OR+boring+OR+automate"),
    ("Show HN offline/local-first", "tags=show_hn&query=local-first+OR+offline+OR+android+OR+self-hosted"),
    ("Show HN niche web utility", "tags=show_hn&query=calculator+OR+converter+OR+tracker+OR+extension+OR+workflow"),
]

# ---------------------------------------------------------------------------
# Bot 3: LaunchWrapperBot v2 — Unwrapped CLI/AI/Self-Hosted Tools & Web-Only Launches
# ---------------------------------------------------------------------------
GITHUB_SEARCH_QUERIES = [
    ("CLI/Python/Rust tools (Wrap to App)", "cli+OR+tool+OR+converter+OR+downloader+OR+ocr+OR+transcription+stars:>50"),
    ("Self-hosted missing Mobile Client", "self-hosted+OR+local-first+OR+homelab+stars:>40"),
    ("On-device AI / Media / Utility", "whisper+OR+ollama+OR+llama+OR+ffmpeg+OR+pdf+tool+stars:>60"),
    ("Niche Android / Kotlin / Flutter", "android+OR+kotlin+OR+flutter+utility+OR+offline+stars:>20"),
]

# ---------------------------------------------------------------------------
# Bot 4: DemandRadarBot v2 — Missing-App & Niche Trade Search Demand (US + VN)
# ---------------------------------------------------------------------------
AUTOCOMPLETE_SEEDS = [
    # US: High-intent unmet-need & niche utility queries
    ("US", "en", "is there an app that "),
    ("US", "en", "app to automatically "),
    ("US", "en", "android app for tracking "),
    ("US", "en", "offline calculator app for "),
    ("US", "en", "free online tool to "),
    ("US", "en", "simple logbook app for "),
    # VN: Hyper-local unmet needs, trades, shop owners, daily tools
    ("VN", "vi", "có app nào giúp "),
    ("VN", "vi", "app dành cho "),
    ("VN", "vi", "ứng dụng tính "),
    ("VN", "vi", "phần mềm quản lý "),
    ("VN", "vi", "cách tự động trên điện thoại "),
    ("VN", "vi", "web công cụ miễn phí "),
]

TRENDS_FEEDS = [
    ("US", "https://trends.google.com/trending/rss?geo=US"),
    ("VN", "https://trends.google.com/trending/rss?geo=VN"),
]
