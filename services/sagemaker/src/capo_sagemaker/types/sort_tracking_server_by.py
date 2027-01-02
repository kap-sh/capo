"""Generated from Smithy shape ``com.amazonaws.sagemaker#SortTrackingServerBy``."""

from typing import Literal, TypeAlias

SortTrackingServerBy: TypeAlias = Literal[
    "Name",
    "CreationTime",
    "Status",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SortTrackingServerBy) -> str:
    return value
