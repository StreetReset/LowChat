from pathlib import Path

from pydantic_settings import BaseSettings

BACKEND_DIR = Path(__file__).resolve().parent.parent
DATABASE_PATH = BACKEND_DIR / "test.db"

class Settings(BaseSettings):
    app_name : str = "Chat with Ollama"
    debug: bool = True
    database_url: str = (
        f"sqlite+aiosqlite:///{DATABASE_PATH.as_posix()}"
    )
    ollama_url: str = "http://127.0.0.1:11434"
    cors_origins: list[str] = [
        "http://localhost:3000",
        "http://localhost:8000",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:8000",
    ]
    ai_models: list[str] = ["qwen3:1.7b"]
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()
