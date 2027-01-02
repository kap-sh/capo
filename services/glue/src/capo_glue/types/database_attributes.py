"""Generated from Smithy shape ``com.amazonaws.glue#DatabaseAttributes``."""

from typing import Literal, TypeAlias

DatabaseAttributes: TypeAlias = Literal[
    "NAME",
    "TARGET_DATABASE",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DatabaseAttributes) -> str:
    return value
