"""Generated from Smithy shape ``com.amazonaws.lambdacore#CoreTimestamp``."""

import datetime
from typing import TypeAlias

CoreTimestamp: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> CoreTimestamp:
    return datetime.datetime.fromisoformat(data.replace("Z", "+00:00"))
