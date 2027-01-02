"""Generated from Smithy shape ``com.amazonaws.lakeformation#DateTime``."""

import datetime
from typing import TypeAlias

DateTime: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> DateTime:
    return datetime.datetime.fromisoformat(data.replace("Z", "+00:00"))
