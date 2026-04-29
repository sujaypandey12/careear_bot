import os

# API key environment variable se lo
# (directly mat likho — security risk)
GROQ_API_KEY = os.environ.get("GROQ_API_KEY")

# Yeh teen models use karenge Self-Consistency ke liye
MODELS = [
    "llama-3.3-70b-versatile",
    "llama-3.1-8b-instant",
    "meta-llama/llama-4-scout-17b-16e-instruct"
]