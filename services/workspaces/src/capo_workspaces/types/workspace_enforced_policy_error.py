"""Generated from Smithy shape ``com.amazonaws.workspaces#WorkspaceEnforcedPolicyError``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_batch_error_message
    import capo_workspaces.types.workspace_enforced_policy_error_code
    import capo_workspaces.types.workspace_enforced_policy_id


class WorkspaceEnforcedPolicyError(TypedDict, closed=True):
    policy_id: (
        "capo_workspaces.types.workspace_enforced_policy_id.WorkspaceEnforcedPolicyId"
    )
    """<p>The identifier of the policy.</p>"""
    error_code: "capo_workspaces.types.workspace_enforced_policy_error_code.WorkspaceEnforcedPolicyErrorCode"
    """<p>The reason that the service couldn't return the item. <code>NOT_FOUND</code> indicates that the item doesn't exist or isn't available to your account.</p>"""
    message: (
        "capo_workspaces.types.agentic_batch_error_message.AgenticBatchErrorMessage"
    )
    """<p>A description of the error.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> WorkspaceEnforcedPolicyError:
    out: WorkspaceEnforcedPolicyError = {}  # type: ignore[typeddict-item]
    if data.get("PolicyId") is not None:
        out["policy_id"] = data["PolicyId"]
    else:
        out["policy_id"] = ""
    if data.get("ErrorCode") is not None:
        import capo_workspaces.types.workspace_enforced_policy_error_code

        out["error_code"] = (
            capo_workspaces.types.workspace_enforced_policy_error_code._deserialize_aws_json_1_1(
                data["ErrorCode"]
            )
        )
    else:
        import typing

        out["error_code"] = typing.cast(
            "capo_workspaces.types.workspace_enforced_policy_error_code.WorkspaceEnforcedPolicyErrorCode",
            "",
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    else:
        out["message"] = ""
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> WorkspaceEnforcedPolicyError:
    out: WorkspaceEnforcedPolicyError = {}  # type: ignore[typeddict-item]
    if data.get("PolicyId") is not None:
        out["policy_id"] = data["PolicyId"]
    else:
        out["policy_id"] = ""
    if data.get("ErrorCode") is not None:
        import capo_workspaces.types.workspace_enforced_policy_error_code

        out["error_code"] = (
            capo_workspaces.types.workspace_enforced_policy_error_code._deserialize_cbor(
                data["ErrorCode"]
            )
        )
    else:
        import typing

        out["error_code"] = typing.cast(
            "capo_workspaces.types.workspace_enforced_policy_error_code.WorkspaceEnforcedPolicyErrorCode",
            "",
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    else:
        out["message"] = ""
    return out
