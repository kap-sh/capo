"""Generated from Smithy shape ``com.amazonaws.workspaces#AssociateAgentEnforcedPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.agent_enforced_policy_id
    import capo_workspaces.types.workspace_id


class AssociateAgentEnforcedPolicyRequest(TypedDict, closed=True):
    workspace_id: "capo_workspaces.types.workspace_id.WorkspaceId"
    """<p>The identifier of the WorkSpace.</p>"""
    policy_id: "capo_workspaces.types.agent_enforced_policy_id.AgentEnforcedPolicyId"
    """<p>The identifier of the policy.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AssociateAgentEnforcedPolicyRequest) -> dict:
    out: dict = {}
    out["WorkspaceId"] = value["workspace_id"]
    out["PolicyId"] = value["policy_id"]
    return out


def deserialize_aws_json_1_1(data: dict) -> AssociateAgentEnforcedPolicyRequest:
    out: AssociateAgentEnforcedPolicyRequest = {}  # type: ignore[typeddict-item]
    if data.get("WorkspaceId") is not None:
        out["workspace_id"] = data["WorkspaceId"]
    else:
        out["workspace_id"] = ""
    if data.get("PolicyId") is not None:
        out["policy_id"] = data["PolicyId"]
    else:
        out["policy_id"] = ""
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AssociateAgentEnforcedPolicyRequest) -> dict:
    out: dict = {}
    out["WorkspaceId"] = value["workspace_id"]
    out["PolicyId"] = value["policy_id"]
    return out


def deserialize_cbor(data: dict) -> AssociateAgentEnforcedPolicyRequest:
    out: AssociateAgentEnforcedPolicyRequest = {}  # type: ignore[typeddict-item]
    if data.get("WorkspaceId") is not None:
        out["workspace_id"] = data["WorkspaceId"]
    else:
        out["workspace_id"] = ""
    if data.get("PolicyId") is not None:
        out["policy_id"] = data["PolicyId"]
    else:
        out["policy_id"] = ""
    return out
