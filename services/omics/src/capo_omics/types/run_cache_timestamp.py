"""Generated from Smithy shape ``com.amazonaws.omics#RunCacheTimestamp``."""

import datetime
from typing import TypeAlias

RunCacheTimestamp: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> RunCacheTimestamp:
    return datetime.datetime.fromisoformat(data.replace("Z", "+00:00"))
