"""Generated from Smithy shape ``com.amazonaws.trustedadvisor#UpdateRecommendationLifecycleStage``."""

from typing import Literal, TypeAlias

UpdateRecommendationLifecycleStage: TypeAlias = Literal[
    "pending_response",
    "in_progress",
    "dismissed",
    "resolved",
]


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateRecommendationLifecycleStage) -> str:
    return value
