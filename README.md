# Crypto Market Intelligence Bot

A Python bot for monitoring crypto prices, derivatives, news, technical analysis, and generating non-trading alerts.

## Setup

Create and activate a virtual environment:

```bash
cd market-intel
python3.11 -m venv .venv
source .venv/bin/activate
```

Install the project and development dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

Copy the environment template and fill in real values only as features are implemented:

```bash
cp .env.example .env
```

Run the tests:

```bash
python -m pytest
```

## Project layout

- `src/market_intel/`: application packages
- `tests/`: pytest tests
- `scripts/`: runnable utility scripts
- `data/`: local runtime data, including SQLite; this directory is gitignored

## Run the project

With the virtual environment activated, start the server:

```bash
market-intel
```

The server listens on `http://127.0.0.1:8000`.

Open `http://127.0.0.1:8000/health` to check that it is running. It should return:

```json
{"status":"ok"}
```

You can also run the module directly:

```bash
python -m market_intel.dashboard.health_server
```

## Database setup

Initialize or migrate the SQLite database:

```bash
python -m market_intel.database
alembic upgrade head
```
