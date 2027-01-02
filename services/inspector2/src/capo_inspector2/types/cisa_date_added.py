"""Generated from Smithy shape ``com.amazonaws.inspector2#CisaDateAdded``."""

import datetime
from typing import TypeAlias

CisaDateAdded: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: float) -> CisaDateAdded:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
