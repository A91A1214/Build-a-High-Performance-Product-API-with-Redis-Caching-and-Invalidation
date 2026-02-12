from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional

class Settings(BaseSettings):
    API_PORT: int = 8080
    REDIS_HOST: str = "redis"
    REDIS_PORT: int = 6379
    CACHE_TTL_SECONDS: int = 3600
    DATABASE_URL: str = "sqlite:///./products.db"

    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()
