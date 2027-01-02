"""Generated from Smithy shape ``com.amazonaws.lightsail#PortInfoSourceType``."""

from typing import Literal, TypeAlias

PortInfoSourceType: TypeAlias = Literal[
    "DEFAULT",
    "INSTANCE",
    "NONE",
    "CLOSED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PortInfoSourceType) -> str:
    return value
