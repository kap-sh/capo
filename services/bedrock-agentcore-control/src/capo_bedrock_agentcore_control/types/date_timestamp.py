"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#DateTimestamp``."""

import datetime
from typing import TypeAlias

DateTimestamp: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> DateTimestamp:
    return datetime.datetime.fromisoformat(data.replace("Z", "+00:00"))
