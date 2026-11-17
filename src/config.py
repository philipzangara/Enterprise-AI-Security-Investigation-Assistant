import os

from dotenv import load_dotenv

load_dotenv()

MODEL_PROVIDER: str = os.getenv("MODEL_PROVIDER", "local")

LOCAL_BASE_URL: str = os.environ["LOCAL_BASE_URL"]
LOCAL_MODEL: str = os.environ["LOCAL_MODEL"]

WORKSPACE_ID: str = os.environ["WORKSPACE_ID"]

TEMPERATURE: float = float(
    os.getenv("TEMPERATURE", "0.2")
)

MAX_TOKENS: int = int(
    os.getenv("MAX_TOKENS", "300")
)

OPENROUTER_API_KEY: str = os.getenv(
    "OPENROUTER_API_KEY",
    ""
)

OPENROUTER_MODEL: str = os.getenv(
    "OPENROUTER_MODEL",
    "openai/gpt-5"
)