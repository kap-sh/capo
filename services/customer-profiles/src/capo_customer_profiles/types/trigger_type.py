"""Generated from Smithy shape ``com.amazonaws.customerprofiles#TriggerType``."""

from typing import Literal, TypeAlias

TriggerType: TypeAlias = Literal[
    "Scheduled",
    "Event",
    "OnDemand",
]


# --- restJson1 ser/de ---
def _serialize_json(value: TriggerType) -> str:
    return value
