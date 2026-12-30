"""Generated from Smithy shape ``com.amazonaws.connectcases#SlaCompletionTime``."""

import datetime
from typing import TypeAlias

SlaCompletionTime: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> SlaCompletionTime:
    return datetime.datetime.fromisoformat(data.replace("Z", "+00:00"))
