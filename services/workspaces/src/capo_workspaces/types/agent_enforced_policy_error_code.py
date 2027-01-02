"""Generated from Smithy shape ``com.amazonaws.workspaces#AgentEnforcedPolicyErrorCode``."""

from typing import Literal, TypeAlias, cast

AgentEnforcedPolicyErrorCode: TypeAlias = Literal["NOT_FOUND",]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> AgentEnforcedPolicyErrorCode:
    return cast(AgentEnforcedPolicyErrorCode, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> AgentEnforcedPolicyErrorCode:
    return cast(AgentEnforcedPolicyErrorCode, data)
