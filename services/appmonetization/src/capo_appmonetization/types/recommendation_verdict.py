"""Generated from Smithy shape ``com.amazonaws.appmonetization#RecommendationVerdict``."""

from typing import Literal, TypeAlias, cast

"""The viability verdict for a recommendation."""
RecommendationVerdict: TypeAlias = Literal[
    "HEALTHY",
    "THIN_MARGIN",
    "NOT_MONETIZABLE",
    "COST_ONLY",
    "COST_NOT_CHECKED",
]


# --- restJson1 ser/de ---
def serialize_json(value: RecommendationVerdict) -> str:
    return value


def deserialize_json(data: str) -> RecommendationVerdict:
    return cast(RecommendationVerdict, data)
