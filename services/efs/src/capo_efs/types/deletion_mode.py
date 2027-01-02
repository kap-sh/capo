"""Generated from Smithy shape ``com.amazonaws.efs#DeletionMode``."""

from typing import Literal, TypeAlias

DeletionMode: TypeAlias = Literal[
    "ALL_CONFIGURATIONS",
    "LOCAL_CONFIGURATION_ONLY",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DeletionMode) -> str:
    return value
