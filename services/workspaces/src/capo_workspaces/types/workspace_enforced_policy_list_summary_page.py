"""Generated from Smithy shape ``com.amazonaws.workspaces#WorkspaceEnforcedPolicyListSummaryPage``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.workspace_enforced_policy_list_summary

WorkspaceEnforcedPolicyListSummaryPage: TypeAlias = list[
    "capo_workspaces.types.workspace_enforced_policy_list_summary.WorkspaceEnforcedPolicyListSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> WorkspaceEnforcedPolicyListSummaryPage:
    import capo_workspaces.types.workspace_enforced_policy_list_summary

    out: WorkspaceEnforcedPolicyListSummaryPage = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.workspace_enforced_policy_list_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> WorkspaceEnforcedPolicyListSummaryPage:
    import capo_workspaces.types.workspace_enforced_policy_list_summary

    out: WorkspaceEnforcedPolicyListSummaryPage = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.workspace_enforced_policy_list_summary._deserialize_cbor(
                item
            )
        )
    return out
