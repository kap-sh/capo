"""Generated from Smithy shape ``com.amazonaws.codestarnotifications#ListTargetsFilterName``."""

from typing import Literal, TypeAlias

ListTargetsFilterName: TypeAlias = Literal[
    "TARGET_TYPE",
    "TARGET_ADDRESS",
    "TARGET_STATUS",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ListTargetsFilterName) -> str:
    return value
