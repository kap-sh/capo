"""Generated from Smithy shape ``com.amazonaws.sesv2#RecommendationActionMode``."""

from typing import Literal, TypeAlias, cast

RecommendationActionMode: TypeAlias = Literal[
    "MANUAL",
    "AUTO",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RecommendationActionMode) -> str:
    return value


def _deserialize_json(data: str) -> RecommendationActionMode:
    return cast(RecommendationActionMode, data)
