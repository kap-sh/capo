"""Generated from Smithy shape ``com.amazonaws.workspaces#AssociateIpGroupsResult``."""

from typing_extensions import TypedDict


class AssociateIpGroupsResult(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AssociateIpGroupsResult:
    out: AssociateIpGroupsResult = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> AssociateIpGroupsResult:
    out: AssociateIpGroupsResult = {}  # type: ignore[typeddict-item]
    return out
