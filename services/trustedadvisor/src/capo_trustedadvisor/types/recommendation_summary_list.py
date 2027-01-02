"""Generated from Smithy shape ``com.amazonaws.trustedadvisor#RecommendationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_trustedadvisor.types.recommendation_summary

RecommendationSummaryList: TypeAlias = list[
    "capo_trustedadvisor.types.recommendation_summary.RecommendationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RecommendationSummaryList:
    import capo_trustedadvisor.types.recommendation_summary

    out: RecommendationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_trustedadvisor.types.recommendation_summary._deserialize_json(item)
        )
    return out
