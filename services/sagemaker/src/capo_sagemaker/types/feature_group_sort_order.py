"""Generated from Smithy shape ``com.amazonaws.sagemaker#FeatureGroupSortOrder``."""

from typing import Literal, TypeAlias

FeatureGroupSortOrder: TypeAlias = Literal[
    "Ascending",
    "Descending",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FeatureGroupSortOrder) -> str:
    return value
