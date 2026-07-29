from dataclasses import dataclass
from pathlib import Path
from dotenv import load_dotenv
import os

load_dotenv()


@dataclass
class Settings:
    telegram_token: str
    gemini_api_key: str
    UPLOAD_FOLDER: Path
    mealie_url: str
    mealie_api_key: str

settings = Settings(
    telegram_token=os.getenv("TELEGRAM_TOKEN", ""),
    gemini_api_key=os.getenv("GEMINI_API_KEY", ""),
    UPLOAD_FOLDER = Path("./data/uploads"),
    mealie_url=os.getenv("MEALIE_URL", ""),
    mealie_api_key=os.getenv("MEALIE_API_KEY", ""),
)

if not settings.telegram_token:
    raise RuntimeError("TELEGRAM_TOKEN not set")

if not settings.gemini_api_key:
    raise RuntimeError("GEMINI_API_KEY not set")