"""Generated from Smithy shape ``com.amazonaws.iot#LastUpdatedAtDate``."""

import datetime
from typing import TypeAlias

LastUpdatedAtDate: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: float) -> LastUpdatedAtDate:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
