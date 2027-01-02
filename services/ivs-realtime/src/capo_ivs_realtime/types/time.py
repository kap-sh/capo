"""Generated from Smithy shape ``com.amazonaws.ivsrealtime#Time``."""

import datetime
from typing import TypeAlias

Time: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> Time:
    return datetime.datetime.fromisoformat(data.replace("Z", "+00:00"))
