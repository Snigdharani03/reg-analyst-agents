"""Application settings loaded from environment variables and the .env file."""

from pydantic_settings import BaseSettings, SettingsConfigDict

DEFAULT_LLM_MODEL = "google_genai:gemini-3.8-flash"


class Settings(BaseSettings):
    """Runtime configuration.

    Values come from environment variables first, then from a `.env` file in the
    working directory, then from the defaults below.
    """

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    llm_model: str = DEFAULT_LLM_MODEL
    """Chat model in `provider:model` form, as accepted by `init_chat_model`."""


settings = Settings()
