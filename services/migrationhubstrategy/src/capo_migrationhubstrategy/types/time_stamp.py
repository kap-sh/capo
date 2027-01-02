"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#TimeStamp``."""

import datetime
from typing import TypeAlias

TimeStamp: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: float) -> TimeStamp:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
