"""Generated from Smithy shape ``com.amazonaws.workspaces#ReconnectEnum``."""

from typing import Literal, TypeAlias, cast

ReconnectEnum: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ReconnectEnum) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> ReconnectEnum:
    return cast(ReconnectEnum, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ReconnectEnum) -> str:
    return value


def _deserialize_cbor(data: str) -> ReconnectEnum:
    return cast(ReconnectEnum, data)
