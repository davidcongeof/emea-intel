"""Database CRUD operations."""

import sqlite3
from typing import Any

from emea_intel.db.connection import get_connection


def _normalize(name: str) -> str:
    """Create canonical name for deduplication."""
    return name.lower().strip().replace("plc", "").replace("ltd", "").replace("inc", "").strip()


class CompanyRepo:
    @staticmethod
    def upsert(company: dict[str, Any]) -> int:
        canonical = _normalize(company["name"])
        with get_connection() as conn:
            existing = conn.execute(
                "SELECT id FROM companies WHERE canonical_name = ?", (canonical,)
            ).fetchone()
            if existing:
                return existing["id"]
            cursor = conn.execute(
                """INSERT INTO companies
                   (name, canonical_name, domain, country, region, industry,
                    sub_industry, size_category, employee_count, revenue_eur,
                    fortune_global, description)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                (
                    company["name"],
                    canonical,
                    company.get("domain"),
                    company["country"],
                    company.get("region"),
                    company["industry"],
                    company.get("sub_industry"),
                    company.get("size_category", "enterprise"),
                    company.get("employee_count"),
                    company.get("revenue_eur"),
                    company.get("fortune_global"),
                    company.get("description"),
                ),
            )
            return cursor.lastrowid

    @staticmethod
    def search(
        country: str | None = None,
        industry: str | None = None,
        name: str | None = None,
        min_score: float | None = None,
    ) -> list[dict]:
        query = """
            SELECT c.*,
                   COALESCE(ps.overall_score, 0) as ai_score,
                   COUNT(DISTINCT s.id) as signal_count,
                   MAX(s.published_date) as latest_signal
            FROM companies c
            LEFT JOIN prospect_scores ps ON ps.company_id = c.id
                AND ps.id = (SELECT MAX(id) FROM prospect_scores WHERE company_id = c.id)
            LEFT JOIN signals s ON s.company_id = c.id
        """
        conditions = []
        params = []
        if country:
            conditions.append("c.country = ?")
            params.append(country.upper())
        if industry:
            conditions.append("c.industry = ?")
            params.append(industry.lower())
        if name:
            conditions.append("c.name LIKE ?")
            params.append(f"%{name}%")
        if conditions:
            query += " WHERE " + " AND ".join(conditions)
        query += " GROUP BY c.id ORDER BY ai_score DESC, c.name ASC"
        if min_score is not None:
            query = f"SELECT * FROM ({query}) WHERE ai_score >= ?"
            params.append(min_score)

        with get_connection() as conn:
            rows = conn.execute(query, params).fetchall()
            return [dict(r) for r in rows]

    @staticmethod
    def get_by_name(name: str) -> dict | None:
        with get_connection() as conn:
            row = conn.execute(
                "SELECT * FROM companies WHERE canonical_name LIKE ? OR name LIKE ?",
                (f"%{_normalize(name)}%", f"%{name}%"),
            ).fetchone()
            return dict(row) if row else None

    @staticmethod
    def count() -> int:
        with get_connection() as conn:
            return conn.execute("SELECT COUNT(*) FROM companies").fetchone()[0]


class SignalRepo:
    @staticmethod
    def insert(signal: dict[str, Any]) -> int:
        with get_connection() as conn:
            cursor = conn.execute(
                """INSERT INTO signals
                   (company_id, signal_type, title, description, source_url,
                    source_type, published_date, confidence, relevance_score,
                    raw_text, llm_analysis)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                (
                    signal["company_id"],
                    signal["signal_type"],
                    signal["title"],
                    signal.get("description"),
                    signal.get("source_url"),
                    signal["source_type"],
                    signal.get("published_date"),
                    signal.get("confidence", 0.5),
                    signal.get("relevance_score", 0.5),
                    signal.get("raw_text"),
                    signal.get("llm_analysis"),
                ),
            )
            return cursor.lastrowid

    @staticmethod
    def bulk_insert(signals: list[dict[str, Any]]) -> int:
        count = 0
        with get_connection() as conn:
            for s in signals:
                try:
                    conn.execute(
                        """INSERT INTO signals
                           (company_id, signal_type, title, description, source_url,
                            source_type, published_date, confidence, relevance_score,
                            raw_text, llm_analysis)
                           VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                        (
                            s["company_id"],
                            s["signal_type"],
                            s["title"],
                            s.get("description"),
                            s.get("source_url"),
                            s["source_type"],
                            s.get("published_date"),
                            s.get("confidence", 0.5),
                            s.get("relevance_score", 0.5),
                            s.get("raw_text"),
                            s.get("llm_analysis"),
                        ),
                    )
                    count += 1
                except sqlite3.IntegrityError:
                    continue
        return count

    @staticmethod
    def search(
        company_id: int | None = None,
        signal_type: str | None = None,
        days_back: int | None = None,
        limit: int = 50,
    ) -> list[dict]:
        query = """
            SELECT s.*, c.name as company_name
            FROM signals s
            JOIN companies c ON c.id = s.company_id
        """
        conditions = []
        params: list[Any] = []
        if company_id:
            conditions.append("s.company_id = ?")
            params.append(company_id)
        if signal_type:
            conditions.append("s.signal_type = ?")
            params.append(signal_type)
        if days_back:
            conditions.append("s.published_date >= date('now', ?)")
            params.append(f"-{days_back} days")
        if conditions:
            query += " WHERE " + " AND ".join(conditions)
        query += " ORDER BY s.published_date DESC LIMIT ?"
        params.append(limit)

        with get_connection() as conn:
            rows = conn.execute(query, params).fetchall()
            return [dict(r) for r in rows]

    @staticmethod
    def count() -> int:
        with get_connection() as conn:
            return conn.execute("SELECT COUNT(*) FROM signals").fetchone()[0]

    @staticmethod
    def for_company(company_id: int) -> list[dict]:
        with get_connection() as conn:
            rows = conn.execute(
                """SELECT * FROM signals WHERE company_id = ?
                   ORDER BY published_date DESC""",
                (company_id,),
            ).fetchall()
            return [dict(r) for r in rows]


class CompetitiveMentionRepo:
    @staticmethod
    def insert(mention: dict[str, Any]) -> int:
        with get_connection() as conn:
            cursor = conn.execute(
                """INSERT INTO competitive_mentions
                   (company_id, signal_id, vendor, mention_context, sentiment,
                    source_url, published_date)
                   VALUES (?, ?, ?, ?, ?, ?, ?)""",
                (
                    mention["company_id"],
                    mention.get("signal_id"),
                    mention["vendor"],
                    mention.get("mention_context"),
                    mention.get("sentiment", "neutral"),
                    mention.get("source_url"),
                    mention.get("published_date"),
                ),
            )
            return cursor.lastrowid

    @staticmethod
    def for_company(company_id: int) -> list[dict]:
        with get_connection() as conn:
            rows = conn.execute(
                """SELECT * FROM competitive_mentions WHERE company_id = ?
                   ORDER BY published_date DESC""",
                (company_id,),
            ).fetchall()
            return [dict(r) for r in rows]

    @staticmethod
    def count() -> int:
        with get_connection() as conn:
            return conn.execute("SELECT COUNT(*) FROM competitive_mentions").fetchone()[0]


class ProspectScoreRepo:
    @staticmethod
    def upsert(company_id: int, scores: dict[str, float]) -> int:
        with get_connection() as conn:
            cursor = conn.execute(
                """INSERT INTO prospect_scores
                   (company_id, overall_score, signal_count, recency_score,
                    intensity_score, relevance_score, competitive_score)
                   VALUES (?, ?, ?, ?, ?, ?, ?)""",
                (
                    company_id,
                    scores["overall_score"],
                    scores.get("signal_count", 0),
                    scores.get("recency_score", 0.0),
                    scores.get("intensity_score", 0.0),
                    scores.get("relevance_score", 0.0),
                    scores.get("competitive_score", 0.0),
                ),
            )
            return cursor.lastrowid

    @staticmethod
    def get_ranked(
        country: str | None = None,
        industry: str | None = None,
        top_n: int = 20,
    ) -> list[dict]:
        query = """
            SELECT c.name, c.country, c.industry, c.domain,
                   ps.overall_score, ps.signal_count, ps.recency_score,
                   ps.intensity_score, ps.relevance_score, ps.competitive_score,
                   ps.scored_at
            FROM prospect_scores ps
            JOIN companies c ON c.id = ps.company_id
            WHERE ps.id IN (
                SELECT MAX(id) FROM prospect_scores GROUP BY company_id
            )
        """
        params: list[Any] = []
        if country:
            query += " AND c.country = ?"
            params.append(country.upper())
        if industry:
            query += " AND c.industry = ?"
            params.append(industry.lower())
        query += " ORDER BY ps.overall_score DESC LIMIT ?"
        params.append(top_n)

        with get_connection() as conn:
            rows = conn.execute(query, params).fetchall()
            return [dict(r) for r in rows]
