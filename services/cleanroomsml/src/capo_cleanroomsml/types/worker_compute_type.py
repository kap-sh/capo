"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#WorkerComputeType``."""

from typing import Literal, TypeAlias, cast

WorkerComputeType: TypeAlias = Literal[
    "CR.1X",
    "CR.4X",
    "CR.8X",
]


# --- restJson1 ser/de ---
def _serialize_json(value: WorkerComputeType) -> str:
    return value


def _deserialize_json(data: str) -> WorkerComputeType:
    return cast(WorkerComputeType, data)
