import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

ROOT = Path(__file__).resolve().parents[2]

WORKSPACE = Path(
    os.getenv("WORKSPACE", str(ROOT))
).resolve()

MODEL = os.getenv(
    "MODEL",
    "beru:latest"
)

OLLAMA_HOST = os.getenv(
    "OLLAMA_HOST",
    "http://127.0.0.1:11434"
)