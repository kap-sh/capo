"""Generated from Smithy shape ``com.amazonaws.outposts#ISO8601Timestamp``."""

import datetime
from typing import TypeAlias

ISO8601Timestamp: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: float) -> ISO8601Timestamp:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
