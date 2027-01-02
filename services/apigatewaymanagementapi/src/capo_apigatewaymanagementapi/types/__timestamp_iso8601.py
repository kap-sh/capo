"""Generated from Smithy shape ``com.amazonaws.apigatewaymanagementapi#__timestampIso8601``."""

import datetime
from typing import TypeAlias

__timestampIso8601: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> __timestampIso8601:
    return datetime.datetime.fromisoformat(data.replace("Z", "+00:00"))
