"""Generated from Smithy shape ``com.amazonaws.lambda#JobTimestamp``."""

import datetime
from typing import TypeAlias

JobTimestamp: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: float) -> JobTimestamp:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
