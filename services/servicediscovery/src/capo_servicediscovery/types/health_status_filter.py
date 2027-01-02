"""Generated from Smithy shape ``com.amazonaws.servicediscovery#HealthStatusFilter``."""

from typing import Literal, TypeAlias

HealthStatusFilter: TypeAlias = Literal[
    "HEALTHY",
    "UNHEALTHY",
    "ALL",
    "HEALTHY_OR_ELSE_ALL",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: HealthStatusFilter) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: HealthStatusFilter) -> str:
    return value
