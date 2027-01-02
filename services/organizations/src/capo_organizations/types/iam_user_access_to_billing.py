"""Generated from Smithy shape ``com.amazonaws.organizations#IAMUserAccessToBilling``."""

from typing import Literal, TypeAlias

IAMUserAccessToBilling: TypeAlias = Literal[
    "ALLOW",
    "DENY",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: IAMUserAccessToBilling) -> str:
    return value
