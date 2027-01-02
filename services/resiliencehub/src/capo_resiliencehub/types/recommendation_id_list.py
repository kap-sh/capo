"""Generated from Smithy shape ``com.amazonaws.resiliencehub#RecommendationIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehub.types.uuid

RecommendationIdList: TypeAlias = list["capo_resiliencehub.types.uuid.Uuid"]


# --- restJson1 ser/de ---
def _serialize_json(value: RecommendationIdList) -> list:
    return list(value)


def _deserialize_json(data: list) -> RecommendationIdList:
    return [item for item in data if item is not None]
