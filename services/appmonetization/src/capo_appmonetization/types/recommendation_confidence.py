"""Generated from Smithy shape ``com.amazonaws.appmonetization#RecommendationConfidence``."""

from typing import Literal, TypeAlias, cast

"""Confidence in a recommendation. `confidenceReason` names the reason for the level."""
RecommendationConfidence: TypeAlias = Literal[
    "HIGH",
    "MEDIUM",
    "LOW",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> RecommendationConfidence:
    return cast(RecommendationConfidence, data)
