"""Generated from Smithy shape ``com.amazonaws.sagemaker#FeatureGroupSortBy``."""

from typing import Literal, TypeAlias

FeatureGroupSortBy: TypeAlias = Literal[
    "Name",
    "FeatureGroupStatus",
    "OfflineStoreStatus",
    "CreationTime",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FeatureGroupSortBy) -> str:
    return value
