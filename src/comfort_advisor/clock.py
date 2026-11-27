"""Default UTC clock; callers can inject a deterministic clock."""
from datetime import UTC, datetime

def utcnow() -> datetime:
    return datetime.now(UTC)
