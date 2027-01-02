"""Generated from Smithy shape ``com.amazonaws.kinesis#ScalingType``."""

from typing import Literal, TypeAlias

ScalingType: TypeAlias = Literal["UNIFORM_SCALING",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ScalingType) -> str:
    return value
