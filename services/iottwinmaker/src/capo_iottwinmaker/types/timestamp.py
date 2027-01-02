"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#Timestamp``."""

import datetime
from typing import TypeAlias

"""supports epoch seconds value"""
Timestamp: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _serialize_json(value: Timestamp) -> float:
    value = (
        value.astimezone(datetime.timezone.utc)
        if value.tzinfo
        else value.replace(tzinfo=datetime.timezone.utc)
    )
    return value.timestamp()


def _deserialize_json(data: float) -> Timestamp:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
