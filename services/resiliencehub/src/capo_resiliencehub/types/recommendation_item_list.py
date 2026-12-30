"""Generated from Smithy shape ``com.amazonaws.resiliencehub#RecommendationItemList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehub.types.recommendation_item

RecommendationItemList: TypeAlias = list[
    "capo_resiliencehub.types.recommendation_item.RecommendationItem"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> RecommendationItemList:
    import capo_resiliencehub.types.recommendation_item

    out: RecommendationItemList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_resiliencehub.types.recommendation_item.deserialize_json(item))
    return out
