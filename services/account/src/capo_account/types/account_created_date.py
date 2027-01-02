"""Generated from Smithy shape ``com.amazonaws.account#AccountCreatedDate``."""

import datetime
from typing import TypeAlias

AccountCreatedDate: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> AccountCreatedDate:
    return datetime.datetime.fromisoformat(data.replace("Z", "+00:00"))
