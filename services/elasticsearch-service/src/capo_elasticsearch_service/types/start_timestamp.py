"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#StartTimestamp``."""

import datetime
from typing import TypeAlias

StartTimestamp: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: float) -> StartTimestamp:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
