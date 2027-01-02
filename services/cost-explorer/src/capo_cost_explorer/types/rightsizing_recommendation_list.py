"""Generated from Smithy shape ``com.amazonaws.costexplorer#RightsizingRecommendationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_explorer.types.rightsizing_recommendation

RightsizingRecommendationList: TypeAlias = list[
    "capo_cost_explorer.types.rightsizing_recommendation.RightsizingRecommendation"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RightsizingRecommendationList:
    import capo_cost_explorer.types.rightsizing_recommendation

    out: RightsizingRecommendationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cost_explorer.types.rightsizing_recommendation._deserialize_aws_json_1_1(
                item
            )
        )
    return out
