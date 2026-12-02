"""Generated from Smithy shape ``com.amazonaws.workspaces#WorkspaceEnforcedPolicyErrorCode``."""

from typing import Literal, TypeAlias, cast

WorkspaceEnforcedPolicyErrorCode: TypeAlias = Literal["NOT_FOUND",]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: WorkspaceEnforcedPolicyErrorCode) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> WorkspaceEnforcedPolicyErrorCode:
    return cast(WorkspaceEnforcedPolicyErrorCode, data)


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: WorkspaceEnforcedPolicyErrorCode) -> str:
    return value


def deserialize_cbor(data: str) -> WorkspaceEnforcedPolicyErrorCode:
    return cast(WorkspaceEnforcedPolicyErrorCode, data)
