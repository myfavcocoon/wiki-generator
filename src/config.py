import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_DIR = PROJECT_ROOT / "data"
OUTPUTS_DIR = DATA_DIR / "outputs"

OUTLINES_DIR = OUTPUTS_DIR / "outlines"
ARTICLES_DIR = OUTPUTS_DIR / "articles"

EXPERIMENTS_DIR = PROJECT_ROOT / "experiments"

# =========================
# LLM CONFIG
# =========================

XAI_API_KEY = os.getenv("XAI_API_KEY")
XAI_BASE_URL = os.getenv("XAI_BASE_URL", "https://api.x.ai/v1")

DEFAULT_TEMPERATURE = float(os.getenv("DEFAULT_TEMPERATURE", 0.2))

# =========================
# MODEL CONFIG
# =========================

OUTLINE_MODEL = os.getenv("OUTLINE_MODEL", "grok-4-1-fast-reasoning")
ARTICLE_MODEL = os.getenv("ARTICLE_MODEL", "grok-4-1-fast-non-reasoning")

# =========================
# RETRIEVAL CONFIG
# =========================

TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

# =========================
# VECTOR DB CONFIG
# =========================

COHERE_API_KEY = os.getenv("COHERE_API_KEY")
# =========================
# CHUNKING CONFIG
# =========================

CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", 400))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", 80))

