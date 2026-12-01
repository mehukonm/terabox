"""
Configuration for Beta Bot Hub Telegram Bot

ALL secrets and private values come ONLY from environment variables
(Heroku Config Vars / Railway Variables / a local .env file).
Nothing secret is hardcoded in this file any more.
"""
import os
import sys
from dotenv import load_dotenv

load_dotenv()


def _env(name, default=""):
    """Read env var; strips spaces and accidental quotes (common Heroku/Railway paste mistake)."""
    v = os.getenv(name)
    if v is None or not v.strip():
        return default
    return v.strip().strip('"').strip("'").strip()


def _env_int(name, default):
    try:
        return int(_env(name, str(default)))
    except ValueError:
        raise SystemExit(f"CONFIG ERROR: {name} must be a whole number (e.g. {default}).")


def _env_float(name, default):
    try:
        return float(_env(name, str(default)))
    except ValueError:
        raise SystemExit(f"CONFIG ERROR: {name} must be a number (e.g. {default}).")


def _env_bool(name, default):
    return _env(name, "true" if default else "false").lower() in ("1", "true", "yes", "on")


# ---------------------------------------------------------------------------
# REQUIRED secrets (set in Variables / .env - never in code)
#   API_ID / API_HASH : https://my.telegram.org -> API development tools
#                       (both must belong to the SAME app)
#   BOT_TOKEN         : from @BotFather
#   ADMIN_IDS         : your numeric Telegram user id(s), comma separated
#   TERABOX_API_URL  : your TeraBox download API (kept secret)
# ---------------------------------------------------------------------------
API_ID_RAW = _env("API_ID")
API_HASH = _env("API_HASH")
BOT_TOKEN = _env("BOT_TOKEN")
ADMIN_IDS_RAW = _env("ADMIN_IDS")
TERABOX_API_URL = _env("TERABOX_API_URL").rstrip("/")

_missing = [n for n, v in {
    "API_ID": API_ID_RAW,
    "API_HASH": API_HASH,
    "BOT_TOKEN": BOT_TOKEN,
    "ADMIN_IDS": ADMIN_IDS_RAW,
    "TERABOX_API_URL": TERABOX_API_URL,
}.items() if not v]
if _missing:
    raise SystemExit(
        "CONFIG ERROR: these environment variables are missing: "
        + ", ".join(_missing)
        + ".  Add them in Heroku Config Vars / Railway Variables (or .env locally)."
    )

if not API_ID_RAW.isdigit():
    raise SystemExit("CONFIG ERROR: API_ID must be only digits (e.g. 12345678), no spaces/letters.")
API_ID = int(API_ID_RAW)

if len(API_HASH) != 32:
    raise SystemExit(
        "CONFIG ERROR: API_HASH must be exactly 32 characters (got %d). "
        "Copy API_ID + API_HASH of the SAME app from https://my.telegram.org" % len(API_HASH)
    )
if ":" not in BOT_TOKEN:
    raise SystemExit("CONFIG ERROR: BOT_TOKEN invalid. Get it from @BotFather.")

try:
    ADMIN_IDS = [int(x.strip()) for x in ADMIN_IDS_RAW.split(",") if x.strip()]
except ValueError:
    raise SystemExit("CONFIG ERROR: ADMIN_IDS must be numeric ids separated by commas, e.g. 123456789,987654321")

# Optional backup TeraBox APIs (comma separated)
TERABOX_BACKUP_APIS = [x.strip().rstrip("/") for x in _env("TERABOX_BACKUP_APIS").split(",") if x.strip()]

# ---------------------------------------------------------------------------
# Telegram channels / groups (kept as they were)
# ---------------------------------------------------------------------------
# Telegram Group & Channel for force-join referral verification
CHANNEL_USERNAME = _env("CHANNEL_USERNAME", "@betabot_support")
GROUP_USERNAME = _env("GROUP_USERNAME", "@BetaBot_hub")

# "Join Bot Updates" button shown under every video
UPDATES_CHANNEL = _env("UPDATES_CHANNEL", "@BetaBot_hub")

# 3 dedicated Telegram logger groups (Telegram groups/supergroups, IDs start with -100)
LOG_GROUP_ID = _env("LOG_GROUP_ID", _env("LOG_CHANNEL_ID", "-1004424419753"))
PAYMENT_LOG_GROUP_ID = _env("PAYMENT_LOG_GROUP_ID", _env("PAYMENT_LOG_CHANNEL", "-1004373603530"))
DATA_LOG_GROUP_ID = _env("DATA_LOG_GROUP_ID", _env("DATA_LOG_CHANNEL", _env("ERROR_LOG_CHANNEL", "-1004370198837")))

# Aliases for backward compatibility
LOG_CHANNEL_ID = LOG_GROUP_ID
PAYMENT_LOG_CHANNEL = PAYMENT_LOG_GROUP_ID
DATA_LOG_CHANNEL = DATA_LOG_GROUP_ID

# ---------------------------------------------------------------------------
# TeraBox cookie (optional)
# ---------------------------------------------------------------------------
TERABOX_COOKIE = _env("TERABOX_COOKIE")

# ---------------------------------------------------------------------------
# Size rules
#   <= MAX_SEND_MB            : video is sent straight into the chat + Watch/Download buttons
#   > MAX_SEND_MB (Telegram)  : no video in chat, only Watch Now / Download Now buttons
#   > MAX_DOWNLOAD_GB (2.99)  : no video in chat, warning shown + Watch Now / Download Now buttons
# Telegram bots can send at most 2000 MB per file.
# ---------------------------------------------------------------------------
MAX_SEND_MB = min(_env_int("MAX_SEND_MB", 2000), 2000)
MAX_DOWNLOAD_GB = _env_float("MAX_DOWNLOAD_GB", 2.99)
MAX_DOWNLOAD_BYTES = int(MAX_DOWNLOAD_GB * 1024 * 1024 * 1024)
# Max size of a file users can send to the bot for upload (Telegram limit = 2000 MB)
MAX_UPLOAD_MB = min(_env_int("MAX_UPLOAD_MB", 2000), 2000)
# How many big downloads run at the same time
MAX_PARALLEL_JOBS = _env_int("MAX_PARALLEL_JOBS", 4)

# ---------------------------------------------------------------------------
# Branding
# ---------------------------------------------------------------------------
BRAND_NAME = _env("BRAND_NAME", "Beta Bot Hub")
BRAND_TAGLINE = _env("BRAND_TAGLINE", "TeraBox Video Downloader & Cloud Uploader")
WELCOME_TYPING = _env_bool("WELCOME_TYPING", True)

# ---------------------------------------------------------------------------
# Built-in web server (Watch Now / Download Now pages).
#   PORT     : Heroku / Railway set this automatically.
#   BASE_URL : public address of this bot, e.g. https://mybot.up.railway.app
#              (auto-detected on Railway / Heroku / Render when possible)
# ---------------------------------------------------------------------------
PORT = _env_int("PORT", 8080)


def _detect_base_url() -> str:
    explicit = _env("BASE_URL").rstrip("/")
    if explicit:
        return explicit if explicit.startswith("http") else f"https://{explicit}"
    if _env("RAILWAY_PUBLIC_DOMAIN"):
        return f"https://{_env('RAILWAY_PUBLIC_DOMAIN')}"
    if _env("RENDER_EXTERNAL_URL"):
        return _env("RENDER_EXTERNAL_URL").rstrip("/")
    if _env("HEROKU_APP_NAME"):
        return f"https://{_env('HEROKU_APP_NAME')}.herokuapp.com"
    return ""


BASE_URL = _detect_base_url()
# How long Watch / Download links stay alive (minutes)
WEB_LINK_TTL_MINUTES = _env_int("WEB_LINK_TTL_MINUTES", 360)
# stream = file streamed through your server (API + CDN link hidden) [recommended]
# redirect = user redirected to the CDN link (saves server bandwidth)
PROXY_MODE = _env("PROXY_MODE", "stream").lower()
# Secret used to sign internal links. Set a random string so links survive restarts.
WEB_SECRET = _env("WEB_SECRET") or os.urandom(16).hex()

# PlayMast Uploader API (uploads go here, users get PlayMast links)
PLAYMAST_API_URL = _env("PLAYMAST_API_URL", "https://playmast-studio-bot.loca.lt")
PLAYMAST_API_TOKEN = _env("PLAYMAST_API_TOKEN")
PLAYMAST_EMAIL = _env("PLAYMAST_EMAIL")
PLAYMAST_PASSWORD = _env("PLAYMAST_PASSWORD")

# Start message photo (URL or Telegram file_id). Empty = text-only start.
START_PIC = _env("START_PIC")

# Auto Payment Gateway
PAYMENT_API_URL = _env("PAYMENT_API_URL", "https://betapaymentgateway.up.railway.app")
PAYMENT_API_KEY = _env("PAYMENT_API_KEY")
PAYMENT_EMAIL_DOMAIN = _env("PAYMENT_EMAIL_DOMAIN", "betabothub.app")
PAYMENT_POLL_SECONDS = _env_int("PAYMENT_POLL_SECONDS", 8)

# Database: MongoDB Atlas URI (falls back to SQLite if empty)
MONGODB_URI = _env("MONGODB_URI")
DB_NAME = _env("DB_NAME", "betabothub")

# Dynamic timers
QR_EXPIRY_MINUTES = _env_int("QR_EXPIRY_MINUTES", 10)
MEDIA_AUTO_DELETE_MINUTES = _env_int("MEDIA_AUTO_DELETE_MINUTES", 5)

# Watermark
WATERMARK_TEXT = _env("WATERMARK_TEXT", "BETA BOT HUB")

# Plan limits
PLANS = {
    "free": {
        "name": "Free Plan",
        "downloads_per_day": 3,
        "uploads_per_day": 3,
        "price": 0
    },
    "pro_7d": {
        "name": "Pro 7 Days",
        "downloads_per_day": 17,
        "uploads_per_day": 15,
        "price": 15,
        "days": 7
    },
    "pro_30d": {
        "name": "Pro 30 Days",
        "downloads_per_day": 17,
        "uploads_per_day": 15,
        "price": 27,
        "days": 30
    },
    "beta_30d": {
        "name": "Beta VIP Monthly",
        "downloads_per_day": 999999,
        "uploads_per_day": 999999,
        "price": 69,
        "days": 30
    }
}
