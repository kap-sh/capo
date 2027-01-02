"""Generated from Smithy shape ``com.amazonaws.ecr#TagStatus``."""

from typing import Literal, TypeAlias

TagStatus: TypeAlias = Literal[
    "TAGGED",
    "UNTAGGED",
    "ANY",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TagStatus) -> str:
    return value
