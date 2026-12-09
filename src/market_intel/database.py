"""SQLAlchemy models and database session helpers."""

from datetime import datetime
from pathlib import Path

from sqlalchemy import CheckConstraint, Float, Text, UniqueConstraint, create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column, sessionmaker

from market_intel.config.settings import get_settings


class Base(DeclarativeBase):
    """Base class for all database models."""


class Candle(Base):
    """OHLCV candle data."""

    __tablename__ = "candles"
    __table_args__ = (
        UniqueConstraint("symbol", "timeframe", "timestamp", name="uq_candle"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    symbol: Mapped[str] = mapped_column(index=True)
    timeframe: Mapped[str] = mapped_column(index=True)
    timestamp: Mapped[datetime] = mapped_column(index=True)
    open: Mapped[float] = mapped_column(Float)
    high: Mapped[float] = mapped_column(Float)
    low: Mapped[float] = mapped_column(Float)
    close: Mapped[float] = mapped_column(Float)
    volume: Mapped[float] = mapped_column(Float)


class Derivative(Base):
    """Funding-rate and open-interest snapshot."""

    __tablename__ = "derivatives"

    id: Mapped[int] = mapped_column(primary_key=True)
    symbol: Mapped[str] = mapped_column(index=True)
    timestamp: Mapped[datetime] = mapped_column(index=True)
    funding_rate: Mapped[float] = mapped_column(Float)
    open_interest: Mapped[float] = mapped_column(Float)


class News(Base):
    """News article and optional AI sentiment analysis."""

    __tablename__ = "news"
    __table_args__ = (
        UniqueConstraint("url", name="uq_news_url"),
        CheckConstraint("sentiment_score IS NULL OR sentiment_score BETWEEN -1 AND 1", name="ck_news_sentiment"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    source: Mapped[str]
    url: Mapped[str] = mapped_column()
    title: Mapped[str]
    summary: Mapped[str]
    published_at: Mapped[datetime]
    fetched_at: Mapped[datetime]
    symbols: Mapped[str]
    sentiment_score: Mapped[float | None] = mapped_column(Float, nullable=True)
    event_type: Mapped[str | None] = mapped_column(nullable=True)
    confidence: Mapped[float | None] = mapped_column(Float, nullable=True)
    analyzed: Mapped[bool] = mapped_column(default=False)


class Signal(Base):
    """Generated market signal and optional trade outcome."""

    __tablename__ = "signals"

    id: Mapped[int] = mapped_column(primary_key=True)
    symbol: Mapped[str] = mapped_column(index=True)
    created_at: Mapped[datetime]
    direction: Mapped[str]
    score: Mapped[float] = mapped_column(Float)
    technical_score: Mapped[float] = mapped_column(Float)
    sentiment_score: Mapped[float] = mapped_column(Float)
    derivatives_score: Mapped[float] = mapped_column(Float)
    entry: Mapped[float] = mapped_column(Float)
    stop_loss: Mapped[float] = mapped_column(Float)
    target: Mapped[float] = mapped_column(Float)
    confidence: Mapped[float] = mapped_column(Float)
    explanation: Mapped[str | None] = mapped_column(Text, nullable=True)
    outcome: Mapped[str | None] = mapped_column(nullable=True)


def create_engine_for_url(database_url: str | None = None):
    """Create a SQLAlchemy engine, ensuring SQLite directories exist."""
    url = database_url or get_settings().database_url

    if url.startswith("sqlite:///"):
        path = url.removeprefix("sqlite:///")
        if path != ":memory:" and "/" in path:
            Path(path).parent.mkdir(parents=True, exist_ok=True)

    return create_engine(url)


def init_db(database_url: str | None = None) -> None:
    """Create all database tables if they do not exist."""
    engine = create_engine_for_url(database_url)
    Base.metadata.create_all(engine)


def get_session(database_url: str | None = None) -> Session:
    """Return a SQLAlchemy session for the configured database."""
    engine = create_engine_for_url(database_url)
    session_factory = sessionmaker(bind=engine, expire_on_commit=False)
    return session_factory()


if __name__ == "__main__":
    init_db()
    print("Database initialized")
