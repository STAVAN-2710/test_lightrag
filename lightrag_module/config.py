"""
Configuration for LightRAG

Loads environment variables and defines configuration constants.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY not found in environment variables")

LLM_MODEL = os.getenv("LLM_MODEL", "gpt-4o-mini")
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "text-embedding-3-large")
EMBEDDING_DIM = int(os.getenv("EMBEDDING_DIM", "3072"))

WORKING_DIR = Path(os.getenv("WORKING_DIR", "./rag_storage"))
DOCUMENTS_DIR = Path("./data/documents/knowledge_base")
QUESTIONS_FILE = Path("./data/questions/crag_sampled_1000.csv")
RESULTS_DIR = Path("./results")

CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", "1200"))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", "100"))
MAX_ASYNC = int(os.getenv("MAX_ASYNC", "4"))
ENABLE_LLM_CACHE = os.getenv("ENABLE_LLM_CACHE", "true").lower() == "true"

TOP_K = int(os.getenv("TOP_K", "40"))
CHUNK_TOP_K = int(os.getenv("CHUNK_TOP_K", "20"))

def validate_config():
    """Validate configuration settings"""
    if not DOCUMENTS_DIR.exists():
        raise FileNotFoundError(f"Documents directory not found: {DOCUMENTS_DIR}")

    if not QUESTIONS_FILE.exists():
        raise FileNotFoundError(f"Questions file not found: {QUESTIONS_FILE}")

    RESULTS_DIR.mkdir(exist_ok=True)
    WORKING_DIR.mkdir(exist_ok=True)

print(f"Configuration loaded:")
print(f"  LLM Model: {LLM_MODEL}")
print(f"  Embedding Model: {EMBEDDING_MODEL}")
print(f"  Working Directory: {WORKING_DIR}")
print(f"  Documents Directory: {DOCUMENTS_DIR}")
