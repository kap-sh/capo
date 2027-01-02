"""Generated from Smithy shape ``com.amazonaws.sesv2#RecommendationImpact``."""

from typing import Literal, TypeAlias, cast

RecommendationImpact: TypeAlias = Literal[
    "LOW",
    "HIGH",
    "NONE",
    "MEDIUM",
    "CRITICAL",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> RecommendationImpact:
    return cast(RecommendationImpact, data)
