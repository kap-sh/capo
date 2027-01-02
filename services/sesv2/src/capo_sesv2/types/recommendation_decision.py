"""Generated from Smithy shape ``com.amazonaws.sesv2#RecommendationDecision``."""

from typing import Literal, TypeAlias

RecommendationDecision: TypeAlias = Literal[
    "ACCEPTED",
    "REJECTED",
    "REVERTED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RecommendationDecision) -> str:
    return value
