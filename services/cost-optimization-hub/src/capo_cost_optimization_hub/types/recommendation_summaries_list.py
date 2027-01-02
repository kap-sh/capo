"""Generated from Smithy shape ``com.amazonaws.costoptimizationhub#RecommendationSummariesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_optimization_hub.types.recommendation_summary

RecommendationSummariesList: TypeAlias = list[
    "capo_cost_optimization_hub.types.recommendation_summary.RecommendationSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> RecommendationSummariesList:
    import capo_cost_optimization_hub.types.recommendation_summary

    out: RecommendationSummariesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cost_optimization_hub.types.recommendation_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
