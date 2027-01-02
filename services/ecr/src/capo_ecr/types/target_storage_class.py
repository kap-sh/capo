"""Generated from Smithy shape ``com.amazonaws.ecr#TargetStorageClass``."""

from typing import Literal, TypeAlias

TargetStorageClass: TypeAlias = Literal[
    "STANDARD",
    "ARCHIVE",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TargetStorageClass) -> str:
    return value
