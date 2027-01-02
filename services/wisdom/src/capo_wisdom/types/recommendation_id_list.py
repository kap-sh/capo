"""Generated from Smithy shape ``com.amazonaws.wisdom#RecommendationIdList``."""

from typing import TypeAlias

RecommendationIdList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: RecommendationIdList) -> list:
    return list(value)


def _deserialize_json(data: list) -> RecommendationIdList:
    return [item for item in data if item is not None]
