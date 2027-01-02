"""Generated from Smithy shape ``com.amazonaws.backupexternal#SizingNodeType``."""

from typing import Literal, TypeAlias

SizingNodeType: TypeAlias = Literal[
    "EC2",
    "VMWARE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SizingNodeType) -> str:
    return value
