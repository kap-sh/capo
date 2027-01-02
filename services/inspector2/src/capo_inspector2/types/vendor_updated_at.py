"""Generated from Smithy shape ``com.amazonaws.inspector2#VendorUpdatedAt``."""

import datetime
from typing import TypeAlias

VendorUpdatedAt: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: float) -> VendorUpdatedAt:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
