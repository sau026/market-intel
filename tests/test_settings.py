"""Tests for application settings."""

from market_intel.config.settings import Settings


def test_settings_defaults() -> None:
    """Verify the default exchange and symbol configuration."""
    settings = Settings(exchange_id="binance", database_url="sqlite:///:memory:")

    assert settings.exchange_id == "binance"
    assert settings.timeframe == "1h"
    assert settings.symbols == ["BTC/USDT", "ETH/USDT", "SOL/USDT", "BNB/USDT", "XRP/USDT"]


def test_settings_parses_symbol_string(monkeypatch) -> None:
    """Verify comma-separated symbols are loaded from the environment."""
    monkeypatch.setenv("SYMBOLS", "BTC/USDT, ETH/USDT")

    settings = Settings(database_url="sqlite:///:memory:")

    assert settings.symbols == ["BTC/USDT", "ETH/USDT"]
