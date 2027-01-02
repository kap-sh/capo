"""Generated from Smithy shape ``com.amazonaws.amplify#webhookCreateTime``."""

import datetime
from typing import TypeAlias

webhookCreateTime: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: float) -> webhookCreateTime:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
