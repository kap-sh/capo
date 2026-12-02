"""Generated from Smithy shape ``com.amazonaws.workspaces#AssociateWorkspaceEnforcedPolicyResult``."""

from typing_extensions import TypedDict


class AssociateWorkspaceEnforcedPolicyResult(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AssociateWorkspaceEnforcedPolicyResult) -> dict:
    out: dict = {}
    return out


def deserialize_aws_json_1_1(data: dict) -> AssociateWorkspaceEnforcedPolicyResult:
    out: AssociateWorkspaceEnforcedPolicyResult = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AssociateWorkspaceEnforcedPolicyResult) -> dict:
    out: dict = {}
    return out


def deserialize_cbor(data: dict) -> AssociateWorkspaceEnforcedPolicyResult:
    out: AssociateWorkspaceEnforcedPolicyResult = {}  # type: ignore[typeddict-item]
    return out
