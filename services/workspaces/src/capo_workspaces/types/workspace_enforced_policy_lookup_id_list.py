"""Generated from Smithy shape ``com.amazonaws.workspaces#WorkspaceEnforcedPolicyLookupIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.workspace_enforced_policy_id

WorkspaceEnforcedPolicyLookupIdList: TypeAlias = list[
    "capo_workspaces.types.workspace_enforced_policy_id.WorkspaceEnforcedPolicyId"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: WorkspaceEnforcedPolicyLookupIdList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: WorkspaceEnforcedPolicyLookupIdList) -> list:
    return list(value)
