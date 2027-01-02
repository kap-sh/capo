"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#DiscoveryFinishedAt``."""

import datetime
from typing import TypeAlias

DiscoveryFinishedAt: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: float) -> DiscoveryFinishedAt:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
