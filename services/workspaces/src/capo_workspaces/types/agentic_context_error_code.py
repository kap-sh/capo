"""Generated from Smithy shape ``com.amazonaws.workspaces#AgenticContextErrorCode``."""

from typing import Literal, TypeAlias, cast

AgenticContextErrorCode: TypeAlias = Literal["NOT_FOUND",]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AgenticContextErrorCode) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> AgenticContextErrorCode:
    return cast(AgenticContextErrorCode, data)


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgenticContextErrorCode) -> str:
    return value


def deserialize_cbor(data: str) -> AgenticContextErrorCode:
    return cast(AgenticContextErrorCode, data)
