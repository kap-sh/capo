"""Generated from Smithy shape ``com.amazonaws.appflow#FlowStatus``."""

from typing import Literal, TypeAlias, cast

FlowStatus: TypeAlias = Literal[
    "Active",
    "Deprecated",
    "Deleted",
    "Draft",
    "Errored",
    "Suspended",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> FlowStatus:
    return cast(FlowStatus, data)
