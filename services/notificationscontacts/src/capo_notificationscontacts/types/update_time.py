"""Generated from Smithy shape ``com.amazonaws.notificationscontacts#UpdateTime``."""

import datetime
from typing import TypeAlias

UpdateTime: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> UpdateTime:
    return datetime.datetime.fromisoformat(data.replace("Z", "+00:00"))
