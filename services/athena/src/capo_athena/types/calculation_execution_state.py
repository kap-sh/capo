"""Generated from Smithy shape ``com.amazonaws.athena#CalculationExecutionState``."""

from typing import Literal, TypeAlias, cast

CalculationExecutionState: TypeAlias = Literal[
    "CREATING",
    "CREATED",
    "QUEUED",
    "RUNNING",
    "CANCELING",
    "CANCELED",
    "COMPLETED",
    "FAILED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: CalculationExecutionState) -> str:
    return value


def _deserialize_json(data: str) -> CalculationExecutionState:
    return cast(CalculationExecutionState, data)
