"""SQLite database connection and schema management."""

import sqlite3
from contextlib import contextmanager
from pathlib import Path

from emea_intel.config import settings

SCHEMA_SQL = """
CREATE TABLE IF NOT EXISTS companies (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    name            TEXT NOT NULL,
    canonical_name  TEXT NOT NULL UNIQUE,
    domain          TEXT,
    country         TEXT NOT NULL,
    region          TEXT,
    industry        TEXT NOT NULL,
    sub_industry    TEXT,
    size_category   TEXT DEFAULT 'enterprise',
    employee_count  INTEGER,
    revenue_eur     REAL,
    fortune_global  INTEGER,
    description     TEXT,
    created_at      TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at      TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_companies_country ON companies(country);
CREATE INDEX IF NOT EXISTS idx_companies_industry ON companies(industry);

CREATE TABLE IF NOT EXISTS signals (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    company_id      INTEGER NOT NULL REFERENCES companies(id),
    signal_type     TEXT NOT NULL,
    title           TEXT NOT NULL,
    description     TEXT,
    source_url      TEXT,
    source_type     TEXT NOT NULL,
    published_date  DATE,
    detected_date   TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    confidence      REAL DEFAULT 0.5,
    relevance_score REAL DEFAULT 0.5,
    raw_text        TEXT,
    llm_analysis    TEXT,
    created_at      TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_signals_company ON signals(company_id);
CREATE INDEX IF NOT EXISTS idx_signals_type ON signals(signal_type);
CREATE INDEX IF NOT EXISTS idx_signals_date ON signals(published_date);

CREATE TABLE IF NOT EXISTS competitive_mentions (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    company_id      INTEGER NOT NULL REFERENCES companies(id),
    signal_id       INTEGER REFERENCES signals(id),
    vendor          TEXT NOT NULL,
    mention_context TEXT,
    sentiment       TEXT DEFAULT 'neutral',
    source_url      TEXT,
    published_date  DATE,
    created_at      TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_competitive_vendor ON competitive_mentions(vendor);
CREATE INDEX IF NOT EXISTS idx_competitive_company ON competitive_mentions(company_id);

CREATE TABLE IF NOT EXISTS prospect_scores (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    company_id      INTEGER NOT NULL REFERENCES companies(id),
    overall_score   REAL NOT NULL,
    signal_count    INTEGER DEFAULT 0,
    recency_score   REAL DEFAULT 0.0,
    intensity_score REAL DEFAULT 0.0,
    relevance_score REAL DEFAULT 0.0,
    competitive_score REAL DEFAULT 0.0,
    scored_at       TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_scores_company ON prospect_scores(company_id);
"""


def get_db_path() -> Path:
    return settings.db_path


def init_db(db_path: Path | None = None) -> None:
    """Create database and apply schema."""
    path = db_path or get_db_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(str(path)) as conn:
        conn.executescript(SCHEMA_SQL)


@contextmanager
def get_connection(db_path: Path | None = None):
    """Context manager for database connections."""
    path = db_path or get_db_path()
    conn = sqlite3.connect(str(path))
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()
