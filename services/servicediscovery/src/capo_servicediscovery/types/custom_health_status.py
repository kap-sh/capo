"""Generated from Smithy shape ``com.amazonaws.servicediscovery#CustomHealthStatus``."""

from typing import Literal, TypeAlias

CustomHealthStatus: TypeAlias = Literal[
    "HEALTHY",
    "UNHEALTHY",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CustomHealthStatus) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CustomHealthStatus) -> str:
    return value
