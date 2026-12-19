"""Generated from Smithy shape ``com.amazonaws.sesv2#RecommendationActionStatus``."""

from typing import Literal, TypeAlias, cast

RecommendationActionStatus: TypeAlias = Literal[
    "PENDING",
    "IN_PROGRESS",
    "SUCCESS",
    "FAILED",
]


# --- restJson1 ser/de ---
def serialize_json(value: RecommendationActionStatus) -> str:
    return value


def deserialize_json(data: str) -> RecommendationActionStatus:
    return cast(RecommendationActionStatus, data)
