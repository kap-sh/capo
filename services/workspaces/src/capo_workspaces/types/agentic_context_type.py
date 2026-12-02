"""Generated from Smithy shape ``com.amazonaws.workspaces#AgenticContextType``."""

from typing import Literal, TypeAlias, cast

AgenticContextType: TypeAlias = Literal[
    "STEERING",
    "SKILL",
    "WORKFLOW",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AgenticContextType) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> AgenticContextType:
    return cast(AgenticContextType, data)


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgenticContextType) -> str:
    return value


def deserialize_cbor(data: str) -> AgenticContextType:
    return cast(AgenticContextType, data)
