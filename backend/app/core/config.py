import os
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    """
    Application settings loaded from environment variables or .env file.
    """
    model_config = SettingsConfigDict(
        env_file=os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), ".env"),
        env_file_encoding="utf-8",
        extra="ignore"
    )

    DATABASE_URL: str = Field(
        default="postgresql+asyncpg://postgres:postgres@db:5432/car_decision_assistant"
    )
    LLM_PROVIDER: str = Field(default="groq")
    GROQ_API_KEY: str = Field(default="gsk_placeholder_key_value")
    LLM_MODEL: str = Field(default="llama-3.1-8b-instant")
    LOG_LEVEL: str = Field(default="INFO")

# Global settings instance
settings = Settings()
