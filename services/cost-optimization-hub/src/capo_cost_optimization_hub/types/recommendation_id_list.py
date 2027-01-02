"""Generated from Smithy shape ``com.amazonaws.costoptimizationhub#RecommendationIdList``."""

from typing import TypeAlias

RecommendationIdList: TypeAlias = list["str"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: RecommendationIdList) -> list:
    return list(value)
