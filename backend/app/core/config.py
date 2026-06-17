from functools import lru_cache
from pathlib import Path

from dotenv import load_dotenv
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "data"
DOCUMENTS_DIR = DATA_DIR / "documents"
VECTOR_DIR = DATA_DIR / "vector_store"
DB_PATH = DATA_DIR / "inventory.db"

load_dotenv(BASE_DIR.parent / ".env", override=True)


class Settings(BaseSettings):
    openai_api_key: str = Field(default="", alias="OPENAI_API_KEY")
    openai_model: str = Field(default="gpt-4o-mini", alias="OPENAI_MODEL")
    email_user: str = Field(default="", alias="EMAIL_USER")
    email_app_password: str = Field(default="", alias="EMAIL_APP_PASSWORD")
    backend_host: str = Field(default="127.0.0.1", alias="BACKEND_HOST")
    backend_port: int = Field(default=8000, alias="BACKEND_PORT")
    frontend_origins: str = Field(
        default="http://localhost:5174,http://127.0.0.1:5174",
        alias="FRONTEND_ORIGINS",
    )

    @property
    def cors_origins(self) -> list[str]:
        return [origin.strip() for origin in self.frontend_origins.split(",") if origin.strip()]

    model_config = SettingsConfigDict(env_file=BASE_DIR.parent / ".env", extra="ignore")


@lru_cache
def get_settings() -> Settings:
    return Settings()
