"""Generated from Smithy shape ``com.amazonaws.timestreamwrite#DimensionValueType``."""

from typing import Literal, TypeAlias

DimensionValueType: TypeAlias = Literal["VARCHAR",]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DimensionValueType) -> str:
    return value
