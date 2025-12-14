"""Configuration module for loading environment variables."""
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Telegram Bot Configuration
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
if not TELEGRAM_BOT_TOKEN:
    raise ValueError("TELEGRAM_BOT_TOKEN is not set in .env file")

# OpenRouter Configuration
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY") or os.getenv("OPENROUTER_KEY")
if not OPENROUTER_API_KEY:
    raise ValueError("OPENROUTER_API_KEY or OPENROUTER_KEY is not set in .env file")

OPENROUTER_SITE_URL = os.getenv("OPENROUTER_SITE_URL", "")
OPENROUTER_SITE_NAME = os.getenv("OPENROUTER_SITE_NAME", "TelegramBot")

# OpenRouter API Settings
OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"

# AI Models for different query types
PERPLEXITY_MODEL = "perplexity/sonar-pro"  # For web search and factual info
CLAUDE_MODEL = "anthropic/claude-sonnet-4.5"  # For complex tasks and applied skills
GEMINI_MODEL = "google/gemini-2.5-flash-lite"  # For casual chat with friends

# Currency settings
USD_TO_RUB_RATE = 90.0  # Exchange rate: 90 RUB per 1 USD

# Pricing per 1M tokens (in USD)
MODEL_PRICING = {
    "perplexity/sonar-pro": {
        "input": 3.0,   # $3 per 1M input tokens
        "output": 15.0,  # $15 per 1M output tokens
        "name": "Perplexity Sonar Pro"
    },
    "anthropic/claude-sonnet-4.5": {
        "input": 3.0,   # $3 per 1M input tokens
        "output": 15.0,  # $15 per 1M output tokens
        "name": "Claude Sonnet 4.5"
    },
    "google/gemini-2.5-flash-lite": {
        "input": 0.10,   # $0.10 per 1M input tokens
        "output": 0.40,  # $0.40 per 1M output tokens
        "name": "Gemini 2.5 Flash Lite"
    }
}

