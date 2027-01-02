"""Generated from Smithy shape ``com.amazonaws.workspaces#AgenticManagementMode``."""

from typing import Literal, TypeAlias, cast

AgenticManagementMode: TypeAlias = Literal[
    "SELF_MANAGED",
    "AMAZON_MANAGED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AgenticManagementMode) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> AgenticManagementMode:
    return cast(AgenticManagementMode, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AgenticManagementMode) -> str:
    return value


def _deserialize_cbor(data: str) -> AgenticManagementMode:
    return cast(AgenticManagementMode, data)
