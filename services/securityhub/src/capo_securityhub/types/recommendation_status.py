"""Generated from Smithy shape ``com.amazonaws.securityhub#RecommendationStatus``."""

from typing import Literal, TypeAlias, cast

RecommendationStatus: TypeAlias = Literal[
    "IN_PROGRESS",
    "SUCCEEDED",
    "FAILED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> RecommendationStatus:
    return cast(RecommendationStatus, data)
