"""Generated from Smithy shape ``com.amazonaws.trustedadvisor#RecommendationAwsServiceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_trustedadvisor.types.recommendation_aws_service

RecommendationAwsServiceList: TypeAlias = list[
    "capo_trustedadvisor.types.recommendation_aws_service.RecommendationAwsService"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RecommendationAwsServiceList:
    return [item for item in data if item is not None]
