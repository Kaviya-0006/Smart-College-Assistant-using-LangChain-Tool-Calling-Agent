"""
Configuration settings for Smart College Assistant AI.
Switch between Ollama (local) and OpenAI by changing MODEL_PROVIDER.
"""

# ─── Model Provider ────────────────────────────────────────────────────────────
# Options: "ollama" | "openai"
MODEL_PROVIDER = "ollama"

# ─── Ollama Settings ───────────────────────────────────────────────────────────
OLLAMA_MODEL = "qwen2.5:3b"          # or "llama3"
OLLAMA_BASE_URL = "http://localhost:11434"

# ─── OpenAI Settings ──────────────────────────────────────────────────────────
OPENAI_MODEL = "gpt-3.5-turbo"      # or "gpt-4o"

# ─── Agent Settings ───────────────────────────────────────────────────────────
AGENT_VERBOSE = True
MAX_ITERATIONS = 10
