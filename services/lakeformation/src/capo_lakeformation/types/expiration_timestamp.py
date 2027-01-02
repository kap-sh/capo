"""Generated from Smithy shape ``com.amazonaws.lakeformation#ExpirationTimestamp``."""

import datetime
from typing import TypeAlias

ExpirationTimestamp: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: float) -> ExpirationTimestamp:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
