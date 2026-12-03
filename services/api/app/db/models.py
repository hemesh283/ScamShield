"""
services.api.app.db.models — SQLAlchemy ORM models for Scam Shield.

Owner: Member 2 (Link & Risk Engine)

Tables:
    - check_logs: Anonymised log of each /check request and its verdict.
    - reports: User-submitted fraud reports.
    - community_flags: Aggregated community report counts per content hash.

TODO:
    - [ ] Add SQLAlchemy (or SQLModel) as a dependency in requirements.txt
    - [ ] Implement Base, engine, SessionLocal setup
    - [ ] Implement CheckLog model
    - [ ] Implement Report model
    - [ ] Implement CommunityFlag model
    - [ ] Add Alembic for migrations
    - [ ] Write DB session dependency for FastAPI
"""

from __future__ import annotations

# ---------------------------------------------------------------------------
# Placeholder class stubs — replace with real SQLAlchemy models
# ---------------------------------------------------------------------------


class CheckLog:
    """Anonymised log entry for a /check request.

    Fields:
        id: Auto-increment primary key.
        content_hash: SHA-256 hash of the original content.
        input_type: 'text', 'url', 'image', or 'audio'.
        verdict: 'scam', 'suspicious', or 'safe'.
        risk_score: 0–100.
        scam_type: Predicted scam type.
        language: Detected language.
        created_at: UTC timestamp.
    """

    def __init__(self) -> None:
        raise NotImplementedError("TODO: implement CheckLog as a SQLAlchemy model")


class Report:
    """User-submitted fraud report.

    Fields:
        id: Auto-increment primary key.
        content_hash: SHA-256 of reported content.
        channel: Reporting channel ('chakshu', '1930', 'cybercrime').
        extra_notes: Optional free-text from the user.
        submitted_at: UTC timestamp.
        status: 'queued', 'submitted', 'failed'.
    """

    def __init__(self) -> None:
        raise NotImplementedError("TODO: implement Report as a SQLAlchemy model")


class CommunityFlag:
    """Aggregated community flag count for a content hash.

    Fields:
        content_hash: SHA-256 of flagged content (primary key).
        flag_count: Number of independent reports.
        last_flagged_at: UTC timestamp of most recent flag.
    """

    def __init__(self) -> None:
        raise NotImplementedError("TODO: implement CommunityFlag as a SQLAlchemy model")
