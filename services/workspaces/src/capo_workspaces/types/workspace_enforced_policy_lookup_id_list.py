"""Generated from Smithy shape ``com.amazonaws.workspaces#WorkspaceEnforcedPolicyLookupIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.workspace_enforced_policy_id

WorkspaceEnforcedPolicyLookupIdList: TypeAlias = list[
    "capo_workspaces.types.workspace_enforced_policy_id.WorkspaceEnforcedPolicyId"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: WorkspaceEnforcedPolicyLookupIdList) -> list:
    return list(value)


def deserialize_aws_json_1_1(data: list) -> WorkspaceEnforcedPolicyLookupIdList:
    return [item for item in data if item is not None]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: WorkspaceEnforcedPolicyLookupIdList) -> list:
    return list(value)


def deserialize_cbor(data: list) -> WorkspaceEnforcedPolicyLookupIdList:
    return [item for item in data if item is not None]
