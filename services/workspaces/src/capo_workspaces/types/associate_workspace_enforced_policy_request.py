"""Generated from Smithy shape ``com.amazonaws.workspaces#AssociateWorkspaceEnforcedPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.workspace_enforced_policy_id
    import capo_workspaces.types.workspace_id


class AssociateWorkspaceEnforcedPolicyRequest(TypedDict, closed=True):
    workspace_id: "capo_workspaces.types.workspace_id.WorkspaceId"
    """<p>The identifier of the WorkSpace.</p>"""
    policy_id: (
        "capo_workspaces.types.workspace_enforced_policy_id.WorkspaceEnforcedPolicyId"
    )
    """<p>The identifier of the policy.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AssociateWorkspaceEnforcedPolicyRequest) -> dict:
    out: dict = {}
    out["WorkspaceId"] = value["workspace_id"]
    out["PolicyId"] = value["policy_id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AssociateWorkspaceEnforcedPolicyRequest) -> dict:
    out: dict = {}
    out["WorkspaceId"] = value["workspace_id"]
    out["PolicyId"] = value["policy_id"]
    return out
