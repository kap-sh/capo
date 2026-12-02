"""Generated from Smithy shape ``com.amazonaws.workspaces#AgenticConnectorAuthType``."""

from typing import Literal, TypeAlias, cast

AgenticConnectorAuthType: TypeAlias = Literal[
    "OAUTH",
    "API_KEY",
    "NONE",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AgenticConnectorAuthType) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> AgenticConnectorAuthType:
    return cast(AgenticConnectorAuthType, data)


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgenticConnectorAuthType) -> str:
    return value


def deserialize_cbor(data: str) -> AgenticConnectorAuthType:
    return cast(AgenticConnectorAuthType, data)
