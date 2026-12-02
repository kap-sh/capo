"""Generated from Smithy shape ``com.amazonaws.athena#CapacityAllocationStatus``."""

from typing import Literal, TypeAlias, cast

CapacityAllocationStatus: TypeAlias = Literal[
    "PENDING",
    "SUCCEEDED",
    "FAILED",
]


# --- restJson1 ser/de ---
def serialize_json(value: CapacityAllocationStatus) -> str:
    return value


def deserialize_json(data: str) -> CapacityAllocationStatus:
    return cast(CapacityAllocationStatus, data)
