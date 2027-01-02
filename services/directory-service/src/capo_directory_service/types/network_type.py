"""Generated from Smithy shape ``com.amazonaws.directoryservice#NetworkType``."""

from typing import Literal, TypeAlias, cast

NetworkType: TypeAlias = Literal[
    "Dual-stack",
    "IPv4",
    "IPv6",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: NetworkType) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> NetworkType:
    return cast(NetworkType, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: NetworkType) -> str:
    return value


def _deserialize_cbor(data: str) -> NetworkType:
    return cast(NetworkType, data)
