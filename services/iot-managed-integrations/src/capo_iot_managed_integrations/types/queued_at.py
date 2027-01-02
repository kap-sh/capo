"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#QueuedAt``."""

import datetime
from typing import TypeAlias

QueuedAt: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: float) -> QueuedAt:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
