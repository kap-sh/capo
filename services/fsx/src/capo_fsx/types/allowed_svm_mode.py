"""Generated from Smithy shape ``com.amazonaws.fsx#AllowedSvmMode``."""

from typing import Literal, TypeAlias, cast

AllowedSvmMode: TypeAlias = Literal[
    "ALL",
    "NONE",
    "SPECIFIED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AllowedSvmMode) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> AllowedSvmMode:
    return cast(AllowedSvmMode, data)
