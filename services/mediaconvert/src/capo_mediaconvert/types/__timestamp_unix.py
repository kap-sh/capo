"""Generated from Smithy shape ``com.amazonaws.mediaconvert#__timestampUnix``."""

import datetime
from typing import TypeAlias

__timestampUnix: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: float) -> __timestampUnix:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
