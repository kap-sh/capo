"""Generated from Smithy shape ``com.amazonaws.backupexternal#SizingNodeType``."""

from typing import Literal, TypeAlias

SizingNodeType: TypeAlias = Literal[
    "EC2",
    "VMWARE",
]


# --- restJson1 ser/de ---
def serialize_json(value: SizingNodeType) -> str:
    return value
