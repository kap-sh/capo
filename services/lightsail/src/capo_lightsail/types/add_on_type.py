"""Generated from Smithy shape ``com.amazonaws.lightsail#AddOnType``."""

from typing import Literal, TypeAlias

AddOnType: TypeAlias = Literal[
    "AutoSnapshot",
    "StopInstanceOnIdle",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AddOnType) -> str:
    return value
