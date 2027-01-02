"""Generated from Smithy shape ``com.amazonaws.sagemaker#AppImageConfigSortKey``."""

from typing import Literal, TypeAlias

AppImageConfigSortKey: TypeAlias = Literal[
    "CreationTime",
    "LastModifiedTime",
    "Name",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AppImageConfigSortKey) -> str:
    return value
