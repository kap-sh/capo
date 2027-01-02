"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#CallingNameStatus``."""

from typing import Literal, TypeAlias, cast

CallingNameStatus: TypeAlias = Literal[
    "Unassigned",
    "UpdateInProgress",
    "UpdateSucceeded",
    "UpdateFailed",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> CallingNameStatus:
    return cast(CallingNameStatus, data)
