"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelPackageGroupSortBy``."""

from typing import Literal, TypeAlias

ModelPackageGroupSortBy: TypeAlias = Literal[
    "Name",
    "CreationTime",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ModelPackageGroupSortBy) -> str:
    return value
