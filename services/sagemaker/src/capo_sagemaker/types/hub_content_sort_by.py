"""Generated from Smithy shape ``com.amazonaws.sagemaker#HubContentSortBy``."""

from typing import Literal, TypeAlias

HubContentSortBy: TypeAlias = Literal[
    "HubContentName",
    "CreationTime",
    "HubContentStatus",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: HubContentSortBy) -> str:
    return value
