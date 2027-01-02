"""Generated from Smithy shape ``com.amazonaws.sagemaker#StudioLifecycleConfigSortKey``."""

from typing import Literal, TypeAlias

StudioLifecycleConfigSortKey: TypeAlias = Literal[
    "CreationTime",
    "LastModifiedTime",
    "Name",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StudioLifecycleConfigSortKey) -> str:
    return value
