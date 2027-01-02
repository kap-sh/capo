"""Generated from Smithy shape ``com.amazonaws.notifications#CreationTime``."""

import datetime
from typing import TypeAlias

CreationTime: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> CreationTime:
    return datetime.datetime.fromisoformat(data.replace("Z", "+00:00"))
