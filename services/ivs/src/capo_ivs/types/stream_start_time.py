"""Generated from Smithy shape ``com.amazonaws.ivs#StreamStartTime``."""

import datetime
from typing import TypeAlias

StreamStartTime: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> StreamStartTime:
    return datetime.datetime.fromisoformat(data.replace("Z", "+00:00"))
