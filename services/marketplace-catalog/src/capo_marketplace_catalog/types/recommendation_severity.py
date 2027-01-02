"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#RecommendationSeverity``."""

from typing import Literal, TypeAlias, cast

RecommendationSeverity: TypeAlias = Literal[
    "BLOCKING",
    "ADVISORY",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> RecommendationSeverity:
    return cast(RecommendationSeverity, data)
