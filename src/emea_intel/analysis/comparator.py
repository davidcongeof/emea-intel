"""Cross-geography and cross-industry comparison logic."""

from emea_intel.db.connection import get_connection
from emea_intel.constants import EMEA_COUNTRIES, INDUSTRY_VERTICALS


def compare_segments(segments: list[str], segment_type: str = "country") -> dict:
    """Compare AI adoption across countries or industries.

    Args:
        segments: List of country codes or industry keys
        segment_type: "country" or "industry"

    Returns:
        Dict mapping segment name -> metrics dict
    """
    results = {}

    for seg in segments:
        if segment_type == "country":
            label = EMEA_COUNTRIES.get(seg, seg)
            filter_col = "c.country"
            filter_val = seg.upper()
        else:
            label = INDUSTRY_VERTICALS.get(seg, seg.title())
            filter_col = "c.industry"
            filter_val = seg.lower()

        with get_connection() as conn:
            # Total companies
            total_companies = conn.execute(
                f"SELECT COUNT(*) FROM companies c WHERE {filter_col} = ?",
                (filter_val,),
            ).fetchone()[0]

            # Total signals
            total_signals = conn.execute(
                f"""SELECT COUNT(*) FROM signals s
                    JOIN companies c ON c.id = s.company_id
                    WHERE {filter_col} = ?""",
                (filter_val,),
            ).fetchone()[0]

            # Average score
            avg_row = conn.execute(
                f"""SELECT AVG(ps.overall_score) as avg_score
                    FROM prospect_scores ps
                    JOIN companies c ON c.id = ps.company_id
                    WHERE ps.id IN (SELECT MAX(id) FROM prospect_scores GROUP BY company_id)
                    AND {filter_col} = ?""",
                (filter_val,),
            ).fetchone()
            avg_score = avg_row[0] if avg_row and avg_row[0] else 0

            # Top company
            top_row = conn.execute(
                f"""SELECT c.name, ps.overall_score
                    FROM prospect_scores ps
                    JOIN companies c ON c.id = ps.company_id
                    WHERE ps.id IN (SELECT MAX(id) FROM prospect_scores GROUP BY company_id)
                    AND {filter_col} = ?
                    ORDER BY ps.overall_score DESC LIMIT 1""",
                (filter_val,),
            ).fetchone()
            top_company = f"{top_row[0]} ({top_row[1]:.0f})" if top_row else "N/A"

        results[label] = {
            "total_companies": total_companies,
            "total_signals": total_signals,
            "avg_score": round(avg_score, 1),
            "top_company": top_company,
        }

    return results
