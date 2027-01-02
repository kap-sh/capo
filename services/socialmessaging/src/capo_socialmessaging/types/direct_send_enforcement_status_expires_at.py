"""Generated from Smithy shape ``com.amazonaws.socialmessaging#DirectSendEnforcementStatusExpiresAt``."""

import datetime
from typing import TypeAlias

DirectSendEnforcementStatusExpiresAt: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: float) -> DirectSendEnforcementStatusExpiresAt:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
