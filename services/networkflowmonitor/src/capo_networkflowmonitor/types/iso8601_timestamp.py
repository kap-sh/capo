"""Generated from Smithy shape ``com.amazonaws.networkflowmonitor#Iso8601Timestamp``."""

import datetime
from typing import TypeAlias

Iso8601Timestamp: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: float) -> Iso8601Timestamp:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
