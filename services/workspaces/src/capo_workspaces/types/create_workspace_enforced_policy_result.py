"""Generated from Smithy shape ``com.amazonaws.workspaces#CreateWorkspaceEnforcedPolicyResult``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_workspaces.errors import DeserializationError

if TYPE_CHECKING:
    import capo_workspaces.types.workspace_enforced_policy_summary


class CreateWorkspaceEnforcedPolicyResult(TypedDict, closed=True):
    policy_summary: "capo_workspaces.types.workspace_enforced_policy_summary.WorkspaceEnforcedPolicySummary"
    """<p>Summary information about the new policy. The response doesn't include the policy document.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CreateWorkspaceEnforcedPolicyResult) -> dict:
    out: dict = {}
    import capo_workspaces.types.workspace_enforced_policy_summary

    out["PolicySummary"] = (
        capo_workspaces.types.workspace_enforced_policy_summary.serialize_aws_json_1_1(
            value["policy_summary"]
        )
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> CreateWorkspaceEnforcedPolicyResult:
    out: CreateWorkspaceEnforcedPolicyResult = {}  # type: ignore[typeddict-item]
    if data.get("PolicySummary") is not None:
        import capo_workspaces.types.workspace_enforced_policy_summary

        out["policy_summary"] = (
            capo_workspaces.types.workspace_enforced_policy_summary.deserialize_aws_json_1_1(
                data["PolicySummary"]
            )
        )
    else:
        raise DeserializationError(
            "CreateWorkspaceEnforcedPolicyResult.policy_summary required"
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CreateWorkspaceEnforcedPolicyResult) -> dict:
    out: dict = {}
    import capo_workspaces.types.workspace_enforced_policy_summary

    out["PolicySummary"] = (
        capo_workspaces.types.workspace_enforced_policy_summary.serialize_cbor(
            value["policy_summary"]
        )
    )
    return out


def deserialize_cbor(data: dict) -> CreateWorkspaceEnforcedPolicyResult:
    out: CreateWorkspaceEnforcedPolicyResult = {}  # type: ignore[typeddict-item]
    if data.get("PolicySummary") is not None:
        import capo_workspaces.types.workspace_enforced_policy_summary

        out["policy_summary"] = (
            capo_workspaces.types.workspace_enforced_policy_summary.deserialize_cbor(
                data["PolicySummary"]
            )
        )
    else:
        raise DeserializationError(
            "CreateWorkspaceEnforcedPolicyResult.policy_summary required"
        )
    return out
