"""Generated from Smithy shape ``com.amazonaws.sesv2#RecommendationActionType``."""

from typing import Literal, TypeAlias, cast

RecommendationActionType: TypeAlias = Literal[
    "SES_MANAGED",
    "CUSTOMER_MANAGED",
]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> RecommendationActionType:
    return cast(RecommendationActionType, data)
