"""Generated from Smithy shape ``com.amazonaws.iot#LastModifiedDate``."""

import datetime
from typing import TypeAlias

LastModifiedDate: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: float) -> LastModifiedDate:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
