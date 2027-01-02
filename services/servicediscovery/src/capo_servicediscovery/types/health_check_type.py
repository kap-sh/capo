"""Generated from Smithy shape ``com.amazonaws.servicediscovery#HealthCheckType``."""

from typing import Literal, TypeAlias, cast

HealthCheckType: TypeAlias = Literal[
    "HTTP",
    "HTTPS",
    "TCP",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: HealthCheckType) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> HealthCheckType:
    return cast(HealthCheckType, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: HealthCheckType) -> str:
    return value


def _deserialize_cbor(data: str) -> HealthCheckType:
    return cast(HealthCheckType, data)
