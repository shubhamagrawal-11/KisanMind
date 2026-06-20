from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    gemini_api_key: str = ""
    roboflow_api_key: str = ""
    roboflow_workspace: str = ""
    roboflow_project: str = ""
    roboflow_version: int = 1
    groq_api_key: str = ""
    hf_api_key: str = ""
    app_env: str = "development"
    upload_dir: str = "uploads"
    database_url: str = "kisanmind.db"
    frontend_url: str = "http://localhost:5173"

    class Config:
        env_file = ".env"


@lru_cache()
def get_settings() -> Settings:
    return Settings()
