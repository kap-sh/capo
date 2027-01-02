"""Generated from Smithy shape ``com.amazonaws.sagemaker#ClusterSortBy``."""

from typing import Literal, TypeAlias

ClusterSortBy: TypeAlias = Literal[
    "CREATION_TIME",
    "NAME",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ClusterSortBy) -> str:
    return value
