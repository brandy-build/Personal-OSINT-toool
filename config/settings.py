"""Configuration settings for OSINT Agent."""

import os
from pathlib import Path

# Project root
PROJECT_ROOT = Path(__file__).parent

# API Keys
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")

# Models
LLM_MODEL = os.getenv("OPENAI_MODEL", "gpt-4")

# Scraping
USE_PROXY = os.getenv("USE_PROXY", "false").lower() == "true"
PROXY_URL = os.getenv("PROXY_URL", "")
USER_AGENT = os.getenv(
    "USER_AGENT",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
)

# Data Source APIs
HUNTER_API_KEY = os.getenv("HUNTER_API_KEY", "")
SHODAN_API_KEY = os.getenv("SHODAN_API_KEY", "")
WHOIS_API_KEY = os.getenv("WHOIS_API_KEY", "")

# Logging
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

# Output
OUTPUT_DIR = PROJECT_ROOT / "output"
OUTPUT_DIR.mkdir(exist_ok=True, parents=True)

# Timeouts
DEFAULT_TIMEOUT = 30
DNS_TIMEOUT = 20
WEB_TIMEOUT = 30
