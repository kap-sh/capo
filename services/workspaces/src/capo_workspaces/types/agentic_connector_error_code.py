"""Generated from Smithy shape ``com.amazonaws.workspaces#AgenticConnectorErrorCode``."""

from typing import Literal, TypeAlias, cast

AgenticConnectorErrorCode: TypeAlias = Literal["NOT_FOUND",]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AgenticConnectorErrorCode) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> AgenticConnectorErrorCode:
    return cast(AgenticConnectorErrorCode, data)


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgenticConnectorErrorCode) -> str:
    return value


def deserialize_cbor(data: str) -> AgenticConnectorErrorCode:
    return cast(AgenticConnectorErrorCode, data)
