"""Generated from Smithy shape ``com.amazonaws.sesv2#RecommendationActionReversibility``."""

from typing import Literal, TypeAlias, cast

RecommendationActionReversibility: TypeAlias = Literal[
    "REVERSIBLE",
    "NOT_REVERSIBLE",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> RecommendationActionReversibility:
    return cast(RecommendationActionReversibility, data)
