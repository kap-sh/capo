"""Generated from Smithy shape ``com.amazonaws.memorydb#ServiceUpdateStatus``."""

from typing import Literal, TypeAlias, cast

ServiceUpdateStatus: TypeAlias = Literal[
    "available",
    "in-progress",
    "complete",
    "scheduled",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ServiceUpdateStatus) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> ServiceUpdateStatus:
    return cast(ServiceUpdateStatus, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ServiceUpdateStatus) -> str:
    return value


def _deserialize_cbor(data: str) -> ServiceUpdateStatus:
    return cast(ServiceUpdateStatus, data)
