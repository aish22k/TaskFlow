from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field

class Settings(BaseSettings):

    DATABASE_URL: str = Field(..., env="DATABASE_URL")
    JWT_SECURITY_KEY: str = Field(..., env="JWT_SECURITY_KEY")
    JWT_ALGORITHM: str = Field(default="HS256", env="JWT_ALGORITHM")

    ACCESS_TOKEN_EXPIRY_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRY_DAYS: int = 7

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="forbid"   # default, but explicit is good
    )

setting = Settings()
