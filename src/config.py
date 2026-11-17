import os

from dotenv import load_dotenv

load_dotenv()

MODEL_PROVIDER = os.getenv("MODEL_PROVIDER", "local")

LOCAL_BASE_URL = os.getenv("LOCAL_BASE_URL")

LOCAL_MODEL = os.getenv("LOCAL_MODEL")

WORKSPACE_ID = os.getenv("WORKSPACE_ID")

TEMPERATURE = float(
    os.getenv("TEMPERATURE", 0.2)
)

MAX_TOKENS = int(
    os.getenv("MAX_TOKENS", 300)
)

OPENROUTER_API_KEY = os.getenv(
    "OPENROUTER_API_KEY"
)

OPENROUTER_MODEL = os.getenv(
    "OPENROUTER_MODEL"
)