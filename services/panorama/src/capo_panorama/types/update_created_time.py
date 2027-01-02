"""Generated from Smithy shape ``com.amazonaws.panorama#UpdateCreatedTime``."""

import datetime
from typing import TypeAlias

UpdateCreatedTime: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: float) -> UpdateCreatedTime:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
