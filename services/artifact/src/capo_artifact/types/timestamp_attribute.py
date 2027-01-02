"""Generated from Smithy shape ``com.amazonaws.artifact#TimestampAttribute``."""

import datetime
from typing import TypeAlias

TimestampAttribute: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> TimestampAttribute:
    return datetime.datetime.fromisoformat(data.replace("Z", "+00:00"))
