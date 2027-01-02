"""Generated from Smithy shape ``com.amazonaws.costoptimizationhub#RecommendationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_optimization_hub.types.recommendation

RecommendationList: TypeAlias = list[
    "capo_cost_optimization_hub.types.recommendation.Recommendation"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> RecommendationList:
    import capo_cost_optimization_hub.types.recommendation

    out: RecommendationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cost_optimization_hub.types.recommendation._deserialize_aws_json_1_0(
                item
            )
        )
    return out
