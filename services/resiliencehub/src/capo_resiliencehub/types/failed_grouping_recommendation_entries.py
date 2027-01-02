"""Generated from Smithy shape ``com.amazonaws.resiliencehub#FailedGroupingRecommendationEntries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehub.types.failed_grouping_recommendation_entry

FailedGroupingRecommendationEntries: TypeAlias = list[
    "capo_resiliencehub.types.failed_grouping_recommendation_entry.FailedGroupingRecommendationEntry"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FailedGroupingRecommendationEntries:
    import capo_resiliencehub.types.failed_grouping_recommendation_entry

    out: FailedGroupingRecommendationEntries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_resiliencehub.types.failed_grouping_recommendation_entry._deserialize_json(
                item
            )
        )
    return out
