"""Generated from Smithy shape ``com.amazonaws.comprehend#FlywheelIterationStatus``."""

from typing import Literal, TypeAlias, cast

FlywheelIterationStatus: TypeAlias = Literal[
    "TRAINING",
    "EVALUATING",
    "COMPLETED",
    "FAILED",
    "STOP_REQUESTED",
    "STOPPED",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> FlywheelIterationStatus:
    return cast(FlywheelIterationStatus, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> FlywheelIterationStatus:
    return cast(FlywheelIterationStatus, data)
