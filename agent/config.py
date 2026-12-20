import os

API_KEY = os.environ.get("LLM_API_KEY") or os.environ.get("GEMINI_API_KEY")
BASE_URL = os.environ.get("LLM_BASE_URL", "https://generativelanguage.googleapis.com/v1beta/openai/")
MODEL = os.environ.get("LLM_MODEL", "gemini-3.8-flash")

if not API_KEY:
    raise RuntimeError("No API key found. Set GEMINI_API_KEY or LLM_API_KEY.")