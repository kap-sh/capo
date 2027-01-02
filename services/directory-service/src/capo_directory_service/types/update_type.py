"""Generated from Smithy shape ``com.amazonaws.directoryservice#UpdateType``."""

from typing import Literal, TypeAlias

UpdateType: TypeAlias = Literal[
    "OS",
    "NETWORK",
    "SIZE",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateType) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdateType) -> str:
    return value
