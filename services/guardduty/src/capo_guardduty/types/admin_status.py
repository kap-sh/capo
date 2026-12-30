"""Generated from Smithy shape ``com.amazonaws.guardduty#AdminStatus``."""

from typing import Literal, TypeAlias, cast

AdminStatus: TypeAlias = Literal[
    "ENABLED",
    "DISABLE_IN_PROGRESS",
]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> AdminStatus:
    return cast(AdminStatus, data)
