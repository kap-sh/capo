"""Generated from Smithy shape ``com.amazonaws.costexplorer#RecommendationIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_explorer.types.recommendation_id

RecommendationIdList: TypeAlias = list[
    "capo_cost_explorer.types.recommendation_id.RecommendationId"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RecommendationIdList) -> list:
    return list(value)
