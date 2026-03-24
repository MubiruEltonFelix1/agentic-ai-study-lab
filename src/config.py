import os
from dotenv import load_dotenv


load_dotenv()

OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
TEMPERATURE = 0.3


def validate_environment() -> None:
    if not OPENAI_API_KEY:
        raise EnvironmentError(
            "OPENAI_API_KEY not found. Create a .env file from .env.example first."
        )
