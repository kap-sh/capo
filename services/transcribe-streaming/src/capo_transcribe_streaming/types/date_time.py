"""Generated from Smithy shape ``com.amazonaws.transcribestreaming#DateTime``."""

import datetime
from typing import TypeAlias

DateTime: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: float) -> DateTime:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
