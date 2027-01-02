"""Generated from Smithy shape ``com.amazonaws.guardduty#TriggerType``."""

from typing import Literal, TypeAlias, cast

TriggerType: TypeAlias = Literal[
    "BACKUP",
    "GUARDDUTY",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> TriggerType:
    return cast(TriggerType, data)
