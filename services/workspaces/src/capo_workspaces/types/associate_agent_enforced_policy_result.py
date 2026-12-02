"""Generated from Smithy shape ``com.amazonaws.workspaces#AssociateAgentEnforcedPolicyResult``."""

from typing_extensions import TypedDict


class AssociateAgentEnforcedPolicyResult(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AssociateAgentEnforcedPolicyResult) -> dict:
    out: dict = {}
    return out


def deserialize_aws_json_1_1(data: dict) -> AssociateAgentEnforcedPolicyResult:
    out: AssociateAgentEnforcedPolicyResult = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AssociateAgentEnforcedPolicyResult) -> dict:
    out: dict = {}
    return out


def deserialize_cbor(data: dict) -> AssociateAgentEnforcedPolicyResult:
    out: AssociateAgentEnforcedPolicyResult = {}  # type: ignore[typeddict-item]
    return out
