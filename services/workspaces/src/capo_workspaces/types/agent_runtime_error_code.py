"""Generated from Smithy shape ``com.amazonaws.workspaces#AgentRuntimeErrorCode``."""

from typing import Literal, TypeAlias, cast

AgentRuntimeErrorCode: TypeAlias = Literal["NOT_FOUND",]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> AgentRuntimeErrorCode:
    return cast(AgentRuntimeErrorCode, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> AgentRuntimeErrorCode:
    return cast(AgentRuntimeErrorCode, data)
