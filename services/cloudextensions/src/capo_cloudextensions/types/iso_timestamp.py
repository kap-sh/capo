"""Generated from Smithy shape ``com.amazonaws.cloudextensions#IsoTimestamp``."""

import datetime
from typing import TypeAlias

IsoTimestamp: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> IsoTimestamp:
    return datetime.datetime.fromisoformat(data.replace("Z", "+00:00"))
