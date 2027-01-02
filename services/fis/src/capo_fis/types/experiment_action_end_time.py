"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentActionEndTime``."""

import datetime
from typing import TypeAlias

ExperimentActionEndTime: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: float) -> ExperimentActionEndTime:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
