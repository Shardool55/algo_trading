from datetime import datetime, timedelta, timezone
from typing import Tuple

_MAP = {"5y":365*5, "3y":365*3, "1y":365, "6m":182, "3m":91, "1m":30, "1w":7, "1d":1}

def resolve_horizon(h: str) -> Tuple[datetime, datetime]:
    """
    Resolve horizon to start and end dates.
    End date is set to yesterday to avoid subscription restrictions on recent data.
    Free tier accounts can access data that's at least 1 day old.
    """
    now = datetime.now(timezone.utc)
    # Set end to yesterday to avoid subscription checks for recent data
    # Free tier accounts can access data that's at least 1 day old
    end = now - timedelta(days=1)
    days = _MAP[h]
    start = end - timedelta(days=days)
    return start, end
