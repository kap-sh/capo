"""Generated from Smithy shape ``com.amazonaws.opensearch#UpdateTimestamp``."""

import datetime
from typing import TypeAlias

UpdateTimestamp: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: float) -> UpdateTimestamp:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
