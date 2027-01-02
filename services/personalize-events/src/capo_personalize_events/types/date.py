"""Generated from Smithy shape ``com.amazonaws.personalizeevents#Date``."""

import datetime
from typing import TypeAlias

Date: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _serialize_json(value: Date) -> float:
    value = (
        value.astimezone(datetime.timezone.utc)
        if value.tzinfo
        else value.replace(tzinfo=datetime.timezone.utc)
    )
    return value.timestamp()
