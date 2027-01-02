"""Generated from Smithy shape ``com.amazonaws.iotwireless#CreationDate``."""

import datetime
from typing import TypeAlias

CreationDate: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _serialize_json(value: CreationDate) -> float:
    value = (
        value.astimezone(datetime.timezone.utc)
        if value.tzinfo
        else value.replace(tzinfo=datetime.timezone.utc)
    )
    return value.timestamp()
