"""Generated from Smithy shape ``com.amazonaws.sesv2#RecommendationDecision``."""

from typing import Literal, TypeAlias, cast

RecommendationDecision: TypeAlias = Literal[
    "ACCEPTED",
    "REJECTED",
    "REVERTED",
]


# --- restJson1 ser/de ---
def serialize_json(value: RecommendationDecision) -> str:
    return value


def deserialize_json(data: str) -> RecommendationDecision:
    return cast(RecommendationDecision, data)
