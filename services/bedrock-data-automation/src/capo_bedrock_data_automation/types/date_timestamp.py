"""Generated from Smithy shape ``com.amazonaws.bedrockdataautomation#DateTimestamp``."""

import datetime
from typing import TypeAlias

"""Time Stamp"""
DateTimestamp: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> DateTimestamp:
    return datetime.datetime.fromisoformat(data.replace("Z", "+00:00"))
