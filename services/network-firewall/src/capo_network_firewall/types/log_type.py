"""Generated from Smithy shape ``com.amazonaws.networkfirewall#LogType``."""

from typing import Literal, TypeAlias, cast

LogType: TypeAlias = Literal[
    "ALERT",
    "FLOW",
    "TLS",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: LogType) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> LogType:
    return cast(LogType, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: LogType) -> str:
    return value


def _deserialize_cbor(data: str) -> LogType:
    return cast(LogType, data)
