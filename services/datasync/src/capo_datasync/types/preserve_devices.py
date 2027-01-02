"""Generated from Smithy shape ``com.amazonaws.datasync#PreserveDevices``."""

from typing import Literal, TypeAlias, cast

PreserveDevices: TypeAlias = Literal[
    "NONE",
    "PRESERVE",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PreserveDevices) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> PreserveDevices:
    return cast(PreserveDevices, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: PreserveDevices) -> str:
    return value


def _deserialize_cbor(data: str) -> PreserveDevices:
    return cast(PreserveDevices, data)
