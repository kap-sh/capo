"""Generated from Smithy shape ``com.amazonaws.workspaces#DeleteWorkspaceEnforcedPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.workspace_enforced_policy_id


class DeleteWorkspaceEnforcedPolicyRequest(TypedDict, closed=True):
    policy_id: (
        "capo_workspaces.types.workspace_enforced_policy_id.WorkspaceEnforcedPolicyId"
    )
    """<p>The identifier of the policy.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteWorkspaceEnforcedPolicyRequest) -> dict:
    out: dict = {}
    out["PolicyId"] = value["policy_id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteWorkspaceEnforcedPolicyRequest) -> dict:
    out: dict = {}
    out["PolicyId"] = value["policy_id"]
    return out
