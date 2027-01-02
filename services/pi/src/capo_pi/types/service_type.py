"""Generated from Smithy shape ``com.amazonaws.pi#ServiceType``."""

from typing import Literal, TypeAlias, cast

ServiceType: TypeAlias = Literal[
    "RDS",
    "DOCDB",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ServiceType) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> ServiceType:
    return cast(ServiceType, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ServiceType) -> str:
    return value


def _deserialize_cbor(data: str) -> ServiceType:
    return cast(ServiceType, data)
