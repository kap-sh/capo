"""Generated from Smithy shape ``com.amazonaws.datasync#TransferMode``."""

from typing import Literal, TypeAlias, cast

TransferMode: TypeAlias = Literal[
    "CHANGED",
    "ALL",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TransferMode) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> TransferMode:
    return cast(TransferMode, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TransferMode) -> str:
    return value


def _deserialize_cbor(data: str) -> TransferMode:
    return cast(TransferMode, data)
