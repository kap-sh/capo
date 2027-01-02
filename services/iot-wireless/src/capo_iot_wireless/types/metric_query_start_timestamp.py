"""Generated from Smithy shape ``com.amazonaws.iotwireless#MetricQueryStartTimestamp``."""

import datetime
from typing import TypeAlias

MetricQueryStartTimestamp: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _serialize_json(value: MetricQueryStartTimestamp) -> float:
    value = (
        value.astimezone(datetime.timezone.utc)
        if value.tzinfo
        else value.replace(tzinfo=datetime.timezone.utc)
    )
    return value.timestamp()


def _deserialize_json(data: float) -> MetricQueryStartTimestamp:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
