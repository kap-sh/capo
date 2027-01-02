"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#DisableTimestamp``."""

import datetime
from typing import TypeAlias

DisableTimestamp: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: float) -> DisableTimestamp:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
