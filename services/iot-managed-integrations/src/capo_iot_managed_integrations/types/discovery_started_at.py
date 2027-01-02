"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#DiscoveryStartedAt``."""

import datetime
from typing import TypeAlias

DiscoveryStartedAt: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: float) -> DiscoveryStartedAt:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
