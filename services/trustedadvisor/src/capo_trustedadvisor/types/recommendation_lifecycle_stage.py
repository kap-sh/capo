"""Generated from Smithy shape ``com.amazonaws.trustedadvisor#RecommendationLifecycleStage``."""

from typing import Literal, TypeAlias, cast

RecommendationLifecycleStage: TypeAlias = Literal[
    "in_progress",
    "pending_response",
    "dismissed",
    "resolved",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> RecommendationLifecycleStage:
    return cast(RecommendationLifecycleStage, data)
