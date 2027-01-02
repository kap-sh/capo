"""Generated from Smithy shape ``com.amazonaws.trustedadvisor#RecommendationResourceSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_trustedadvisor.types.recommendation_resource_summary

RecommendationResourceSummaryList: TypeAlias = list[
    "capo_trustedadvisor.types.recommendation_resource_summary.RecommendationResourceSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RecommendationResourceSummaryList:
    import capo_trustedadvisor.types.recommendation_resource_summary

    out: RecommendationResourceSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_trustedadvisor.types.recommendation_resource_summary._deserialize_json(
                item
            )
        )
    return out
