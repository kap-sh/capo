"""Generated from Smithy shape ``com.amazonaws.medialive#__timestampIso8601``."""

import datetime
from typing import TypeAlias

"""Placeholder documentation for __timestampIso8601"""
__timestampIso8601: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> __timestampIso8601:
    return datetime.datetime.fromisoformat(data.replace("Z", "+00:00"))
