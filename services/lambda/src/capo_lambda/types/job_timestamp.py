"""Generated from Smithy shape ``com.amazonaws.lambda#JobTimestamp``."""

import datetime
from typing import TypeAlias

JobTimestamp: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def serialize_json(value: JobTimestamp) -> float:
    value = (
        value.astimezone(datetime.timezone.utc)
        if value.tzinfo
        else value.replace(tzinfo=datetime.timezone.utc)
    )
    return value.timestamp()


def deserialize_json(data: float) -> JobTimestamp:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
