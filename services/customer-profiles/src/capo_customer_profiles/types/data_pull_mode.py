"""Generated from Smithy shape ``com.amazonaws.customerprofiles#DataPullMode``."""

from typing import Literal, TypeAlias

DataPullMode: TypeAlias = Literal[
    "Incremental",
    "Complete",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DataPullMode) -> str:
    return value
