"""Application configuration via environment variables."""

from pathlib import Path
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    anthropic_api_key: str = ""
    newsapi_key: str = ""
    db_path: Path = Path.home() / ".emea-intel" / "intel.db"
    claude_model_extraction: str = "claude-haiku-4-20250414"
    claude_model_analysis: str = "claude-sonnet-4-20250514"

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8"}


settings = Settings()
