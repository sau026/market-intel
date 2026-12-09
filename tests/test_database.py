"""Tests for SQLAlchemy database models."""

from datetime import datetime, timezone

from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from market_intel.database import Base, Candle, Derivative, News, Signal


def test_database_tables_insert_and_read() -> None:
    """Create all tables in memory and read one row from each table."""
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)
    now = datetime(2026, 1, 1, tzinfo=timezone.utc)

    with Session(engine) as session:
        session.add_all([
            Candle(
                symbol="BTC/USDT", timeframe="1h", timestamp=now,
                open=100.0, high=105.0, low=99.0, close=104.0, volume=12.0,
            ),
            Derivative(
                symbol="BTC/USDT", timestamp=now,
                funding_rate=0.0001, open_interest=1_000_000.0,
            ),
            News(
                source="Example", url="https://example.com/news", title="Test",
                summary="Summary", published_at=now, fetched_at=now,
                symbols="BTC/USDT", sentiment_score=0.5, event_type="listing",
                confidence=0.8, analyzed=True,
            ),
            Signal(
                symbol="BTC/USDT", created_at=now, direction="long", score=0.7,
                technical_score=0.6, sentiment_score=0.5, derivatives_score=0.4,
                entry=104.0, stop_loss=99.0, target=112.0, confidence=0.8,
                explanation="Bullish setup", outcome=None,
            ),
        ])
        session.commit()

        assert session.query(Candle).count() == 1
        assert session.query(Derivative).count() == 1
        assert session.query(News).count() == 1
        assert session.query(Signal).count() == 1

        candle = session.query(Candle).one()
        news = session.query(News).one()
        assert candle.close == 104.0
        assert news.url == "https://example.com/news"
