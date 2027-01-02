"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListAIRecommendationJobsSortBy``."""

from typing import Literal, TypeAlias

ListAIRecommendationJobsSortBy: TypeAlias = Literal[
    "Name",
    "CreationTime",
    "Status",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListAIRecommendationJobsSortBy) -> str:
    return value
