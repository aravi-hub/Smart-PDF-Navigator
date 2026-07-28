import os
from dotenv import load_dotenv

load_dotenv()


def get_api_key() -> str:
    """Return Gemini API key."""

    api_key = os.getenv("GOOGLE_API_KEY")

    if not api_key:
        raise EnvironmentError(
            "GOOGLE_API_KEY not found in .env"
        )

    return api_key


def ensure_directory(path: str):
    """Create directory if it doesn't exist."""

    os.makedirs(path, exist_ok=True)