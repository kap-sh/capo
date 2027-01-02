"""Generated from Smithy shape ``com.amazonaws.imagebuilder#WorkflowStepActionType``."""

from typing import Literal, TypeAlias

WorkflowStepActionType: TypeAlias = Literal[
    "RESUME",
    "STOP",
]


# --- restJson1 ser/de ---
def _serialize_json(value: WorkflowStepActionType) -> str:
    return value
