"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListInferenceRecommendationsJobsSortBy``."""

from typing import Literal, TypeAlias

ListInferenceRecommendationsJobsSortBy: TypeAlias = Literal[
    "Name",
    "CreationTime",
    "Status",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListInferenceRecommendationsJobsSortBy) -> str:
    return value
