"""Application configuration loaded from environment variables."""

import json
from functools import lru_cache
from typing import Annotated

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, NoDecode, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime settings for exchanges, data sources, and storage."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )

    exchange_id: str = "binance"
    symbols: Annotated[list[str], NoDecode] = Field(
        default_factory=lambda: [
            "BTC/USDT",
            "ETH/USDT",
            "SOL/USDT",
            "BNB/USDT",
            "XRP/USDT",
        ]
    )
    timeframe: str = "1h"
    database_url: str = "sqlite:///data/market.db"

    cryptopanic_api_key: str | None = None
    llm_api_key: str | None = None
    llm_model: str | None = None
    telegram_bot_token: str | None = None
    telegram_chat_id: str | None = None

    @field_validator("symbols", mode="before")
    @classmethod
    def parse_symbols(cls, value: object) -> object:
        """Accept symbols as a comma-separated environment string or JSON list."""
        if isinstance(value, str):
            try:
                parsed = json.loads(value)
            except json.JSONDecodeError:
                parsed = None

            if isinstance(parsed, list):
                return [str(symbol).strip() for symbol in parsed if str(symbol).strip()]

            return [symbol.strip() for symbol in value.split(",") if symbol.strip()]
        return value


@lru_cache
def get_settings() -> Settings:
    """Return cached application settings."""
    return Settings()


if __name__ == "__main__":
    print(get_settings().model_dump())
