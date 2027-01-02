"""Generated from Smithy shape ``com.amazonaws.sagemakerjobruntime#CompletionStatus``."""

from typing import Literal, TypeAlias

"""Allowed target statuses for the CompleteTrajectory operation."""
CompletionStatus: TypeAlias = Literal[
    "ready",
    "failed",
]


# --- restJson1 ser/de ---
def _serialize_json(value: CompletionStatus) -> str:
    return value
