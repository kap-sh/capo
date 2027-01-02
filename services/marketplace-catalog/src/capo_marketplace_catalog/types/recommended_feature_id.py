"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#RecommendedFeatureId``."""

from typing import Literal, TypeAlias, cast

RecommendedFeatureId: TypeAlias = Literal[
    "REQUEST_PRIVATE_OFFER",
    "REQUEST_A_DEMO",
    "PROMOTIONAL_MEDIA",
    "FREE_TRIAL",
    "QUICK_LAUNCH",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> RecommendedFeatureId:
    return cast(RecommendedFeatureId, data)
