"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ContentRecommendationStatus``."""

from typing import Literal, TypeAlias, cast

ContentRecommendationStatus: TypeAlias = Literal[
    "GENERATED",
    "INSUFFICIENT_CONTEXT",
]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> ContentRecommendationStatus:
    return cast(ContentRecommendationStatus, data)
