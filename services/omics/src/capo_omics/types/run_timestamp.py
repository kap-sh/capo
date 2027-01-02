"""Generated from Smithy shape ``com.amazonaws.omics#RunTimestamp``."""

import datetime
from typing import TypeAlias

RunTimestamp: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> RunTimestamp:
    return datetime.datetime.fromisoformat(data.replace("Z", "+00:00"))
