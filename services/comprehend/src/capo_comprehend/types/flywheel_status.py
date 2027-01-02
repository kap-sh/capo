"""Generated from Smithy shape ``com.amazonaws.comprehend#FlywheelStatus``."""

from typing import Literal, TypeAlias, cast

FlywheelStatus: TypeAlias = Literal[
    "CREATING",
    "ACTIVE",
    "UPDATING",
    "DELETING",
    "FAILED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FlywheelStatus) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> FlywheelStatus:
    return cast(FlywheelStatus, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: FlywheelStatus) -> str:
    return value


def _deserialize_cbor(data: str) -> FlywheelStatus:
    return cast(FlywheelStatus, data)
