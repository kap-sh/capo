"""Generated from Smithy prelude shape ``smithy.api#Timestamp``."""

import datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: float) -> datetime.datetime:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
