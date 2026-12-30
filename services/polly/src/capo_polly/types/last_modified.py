"""Generated from Smithy shape ``com.amazonaws.polly#LastModified``."""

import datetime
from typing import TypeAlias

LastModified: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def deserialize_json(data: float) -> LastModified:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
