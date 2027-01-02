"""Generated from Smithy shape ``com.amazonaws.codedeploy#TrafficRoutingType``."""

from typing import Literal, TypeAlias, cast

TrafficRoutingType: TypeAlias = Literal[
    "TimeBasedCanary",
    "TimeBasedLinear",
    "AllAtOnce",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TrafficRoutingType) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> TrafficRoutingType:
    return cast(TrafficRoutingType, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TrafficRoutingType) -> str:
    return value


def _deserialize_cbor(data: str) -> TrafficRoutingType:
    return cast(TrafficRoutingType, data)
