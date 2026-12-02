"""Generated from Smithy shape ``com.amazonaws.workspaces#WorkspaceCategory``."""

from typing import Literal, TypeAlias, cast

WorkspaceCategory: TypeAlias = Literal[
    "PERSONAL",
    "AGENTIC",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: WorkspaceCategory) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> WorkspaceCategory:
    return cast(WorkspaceCategory, data)


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: WorkspaceCategory) -> str:
    return value


def deserialize_cbor(data: str) -> WorkspaceCategory:
    return cast(WorkspaceCategory, data)
