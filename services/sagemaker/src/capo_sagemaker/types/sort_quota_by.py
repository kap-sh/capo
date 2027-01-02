"""Generated from Smithy shape ``com.amazonaws.sagemaker#SortQuotaBy``."""

from typing import Literal, TypeAlias

SortQuotaBy: TypeAlias = Literal[
    "Name",
    "CreationTime",
    "Status",
    "ClusterArn",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SortQuotaBy) -> str:
    return value
