"""Generated from Smithy shape ``com.amazonaws.servicecatalogappregistry#Timestamp``."""

import datetime
from typing import TypeAlias

Timestamp: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> Timestamp:
    return datetime.datetime.fromisoformat(data.replace("Z", "+00:00"))
