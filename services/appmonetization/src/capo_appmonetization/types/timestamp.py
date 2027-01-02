"""Generated from Smithy shape ``com.amazonaws.appmonetization#Timestamp``."""

import datetime
from typing import TypeAlias

"""A point in time, represented in ISO 8601 date-time format in UTC (for example, "2026-07-26T15:04:05Z")."""
Timestamp: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _serialize_json(value: Timestamp) -> float:
    value = (
        value.astimezone(datetime.timezone.utc)
        if value.tzinfo
        else value.replace(tzinfo=datetime.timezone.utc)
    )
    return value.timestamp()


def _deserialize_json(data: float) -> Timestamp:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
