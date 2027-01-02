"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#NotificationConfigurationCreatedAt``."""

import datetime
from typing import TypeAlias

NotificationConfigurationCreatedAt: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: float) -> NotificationConfigurationCreatedAt:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
