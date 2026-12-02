"""
Configuration module for ApexAgent.
Loads settings from .env file and provides typed application configuration.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Base workspace directory
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

# Telegram Bot Config
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "").strip()

# Parse allowed numeric IDs
_allowed_raw = os.getenv("ALLOWED_USER_IDS", "").strip()
ALLOWED_USER_IDS = set()
if _allowed_raw:
    for item in _allowed_raw.split(","):
        item = item.strip()
        if item.isdigit():
            ALLOWED_USER_IDS.add(int(item))

# Ollama Configuration
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434").rstrip("/")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "qwen3:0.6b")

# Agent Behavior Config
MAX_PLANNING_STEPS = int(os.getenv("MAX_PLANNING_STEPS", "8"))
AUTO_SEND_SCREENSHOTS = os.getenv("AUTO_SEND_SCREENSHOTS", "true").lower() in ("true", "1", "yes")
ENABLE_LIVE_THINKING = os.getenv("ENABLE_LIVE_THINKING", "true").lower() in ("true", "1", "yes")

# Directories
STORAGE_DIR = BASE_DIR / "storage"
SCREENSHOTS_DIR = STORAGE_DIR / "screenshots"
SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)
