"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentEndTime``."""

import datetime
from typing import TypeAlias

ExperimentEndTime: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: float) -> ExperimentEndTime:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
