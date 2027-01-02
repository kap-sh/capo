"""Generated from Smithy shape ``com.amazonaws.sagemaker#SortClusterSchedulerConfigBy``."""

from typing import Literal, TypeAlias

SortClusterSchedulerConfigBy: TypeAlias = Literal[
    "Name",
    "CreationTime",
    "Status",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SortClusterSchedulerConfigBy) -> str:
    return value
