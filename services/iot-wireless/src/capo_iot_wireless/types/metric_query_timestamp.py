"""Generated from Smithy shape ``com.amazonaws.iotwireless#MetricQueryTimestamp``."""

import datetime
from typing import TypeAlias

MetricQueryTimestamp: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: float) -> MetricQueryTimestamp:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
