"""Generated from Smithy shape ``com.amazonaws.chimesdkmediapipelines#MediaPipelineStatusUpdate``."""

from typing import Literal, TypeAlias

MediaPipelineStatusUpdate: TypeAlias = Literal[
    "Pause",
    "Resume",
]


# --- restJson1 ser/de ---
def serialize_json(value: MediaPipelineStatusUpdate) -> str:
    return value
