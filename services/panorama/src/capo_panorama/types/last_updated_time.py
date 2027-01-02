"""Generated from Smithy shape ``com.amazonaws.panorama#LastUpdatedTime``."""

import datetime
from typing import TypeAlias

LastUpdatedTime: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: float) -> LastUpdatedTime:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
