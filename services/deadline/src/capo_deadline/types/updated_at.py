"""Generated from Smithy shape ``com.amazonaws.deadline#UpdatedAt``."""

import datetime
from typing import TypeAlias

UpdatedAt: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> UpdatedAt:
    return datetime.datetime.fromisoformat(data.replace("Z", "+00:00"))
