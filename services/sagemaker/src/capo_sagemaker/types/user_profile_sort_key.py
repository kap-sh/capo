"""Generated from Smithy shape ``com.amazonaws.sagemaker#UserProfileSortKey``."""

from typing import Literal, TypeAlias

UserProfileSortKey: TypeAlias = Literal[
    "CreationTime",
    "LastModifiedTime",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UserProfileSortKey) -> str:
    return value
