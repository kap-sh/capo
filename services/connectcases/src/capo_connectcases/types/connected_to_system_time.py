"""Generated from Smithy shape ``com.amazonaws.connectcases#ConnectedToSystemTime``."""

import datetime
from typing import TypeAlias

ConnectedToSystemTime: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ConnectedToSystemTime:
    return datetime.datetime.fromisoformat(data.replace("Z", "+00:00"))
