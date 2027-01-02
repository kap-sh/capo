"""Generated from Smithy shape ``com.amazonaws.connectcases#LastModifiedTime``."""

import datetime
from typing import TypeAlias

LastModifiedTime: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> LastModifiedTime:
    return datetime.datetime.fromisoformat(data.replace("Z", "+00:00"))
