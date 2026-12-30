"""Generated from Smithy shape ``com.amazonaws.resiliencehub#GroupingRecommendationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehub.types.grouping_recommendation

GroupingRecommendationList: TypeAlias = list[
    "capo_resiliencehub.types.grouping_recommendation.GroupingRecommendation"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> GroupingRecommendationList:
    import capo_resiliencehub.types.grouping_recommendation

    out: GroupingRecommendationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_resiliencehub.types.grouping_recommendation.deserialize_json(item)
        )
    return out
