"""Generated from Smithy shape ``com.amazonaws.workspaces#WorkspaceEnforcedPolicyErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.workspace_enforced_policy_error

WorkspaceEnforcedPolicyErrorList: TypeAlias = list[
    "capo_workspaces.types.workspace_enforced_policy_error.WorkspaceEnforcedPolicyError"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> WorkspaceEnforcedPolicyErrorList:
    import capo_workspaces.types.workspace_enforced_policy_error

    out: WorkspaceEnforcedPolicyErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.workspace_enforced_policy_error._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> WorkspaceEnforcedPolicyErrorList:
    import capo_workspaces.types.workspace_enforced_policy_error

    out: WorkspaceEnforcedPolicyErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.workspace_enforced_policy_error._deserialize_cbor(
                item
            )
        )
    return out
