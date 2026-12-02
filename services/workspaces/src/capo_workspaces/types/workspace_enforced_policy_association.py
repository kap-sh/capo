"""Generated from Smithy shape ``com.amazonaws.workspaces#WorkspaceEnforcedPolicyAssociation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_runtime_error_message
    import capo_workspaces.types.enforced_policy_error_code
    import capo_workspaces.types.enforced_policy_sync_status
    import capo_workspaces.types.workspace_enforced_policy_id


class WorkspaceEnforcedPolicyAssociation(TypedDict, closed=True):
    policy_id: (
        "capo_workspaces.types.workspace_enforced_policy_id.WorkspaceEnforcedPolicyId"
    )
    """<p>The identifier of the policy.</p>"""
    sync_status: NotRequired[
        "capo_workspaces.types.enforced_policy_sync_status.EnforcedPolicySyncStatus"
    ]
    """<p>Whether the policy is applied:</p> <ul> <li> <p> <code>PENDING_UPDATE</code> – The WorkSpace hasn't confirmed the policy yet.</p> </li> <li> <p> <code>IN_SYNC</code> – The policy is applied.</p> </li> <li> <p> <code>FAILED</code> – The policy isn't applied.</p> </li> </ul> <p>This field isn't returned if the service can't determine the status. Don't treat a missing value as <code>IN_SYNC</code>.</p>"""
    error_code: NotRequired[
        "capo_workspaces.types.enforced_policy_error_code.EnforcedPolicyErrorCode"
    ]
    """<p>The reason that the policy wasn't applied. This field is returned only when <code>SyncStatus</code> is <code>FAILED</code> because of this policy. If <code>SyncStatus</code> is <code>FAILED</code> and this field isn't returned, the failure has another cause.</p>"""
    error_message: NotRequired[
        "capo_workspaces.types.agentic_runtime_error_message.AgenticRuntimeErrorMessage"
    ]
    """<p>A description of why the policy wasn't applied to the WorkSpace. This field is usually returned when <code>ErrorCode</code> is returned.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: WorkspaceEnforcedPolicyAssociation) -> dict:
    out: dict = {}
    out["PolicyId"] = value["policy_id"]
    if "sync_status" in value:
        import capo_workspaces.types.enforced_policy_sync_status

        out["SyncStatus"] = (
            capo_workspaces.types.enforced_policy_sync_status.serialize_aws_json_1_1(
                value["sync_status"]
            )
        )
    if "error_code" in value:
        import capo_workspaces.types.enforced_policy_error_code

        out["ErrorCode"] = (
            capo_workspaces.types.enforced_policy_error_code.serialize_aws_json_1_1(
                value["error_code"]
            )
        )
    if "error_message" in value:
        out["ErrorMessage"] = value["error_message"]
    return out


def deserialize_aws_json_1_1(data: dict) -> WorkspaceEnforcedPolicyAssociation:
    out: WorkspaceEnforcedPolicyAssociation = {}  # type: ignore[typeddict-item]
    if data.get("PolicyId") is not None:
        out["policy_id"] = data["PolicyId"]
    else:
        out["policy_id"] = ""
    if data.get("SyncStatus") is not None:
        import capo_workspaces.types.enforced_policy_sync_status

        out["sync_status"] = (
            capo_workspaces.types.enforced_policy_sync_status.deserialize_aws_json_1_1(
                data["SyncStatus"]
            )
        )
    if data.get("ErrorCode") is not None:
        import capo_workspaces.types.enforced_policy_error_code

        out["error_code"] = (
            capo_workspaces.types.enforced_policy_error_code.deserialize_aws_json_1_1(
                data["ErrorCode"]
            )
        )
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: WorkspaceEnforcedPolicyAssociation) -> dict:
    out: dict = {}
    out["PolicyId"] = value["policy_id"]
    if "sync_status" in value:
        import capo_workspaces.types.enforced_policy_sync_status

        out["SyncStatus"] = (
            capo_workspaces.types.enforced_policy_sync_status.serialize_cbor(
                value["sync_status"]
            )
        )
    if "error_code" in value:
        import capo_workspaces.types.enforced_policy_error_code

        out["ErrorCode"] = (
            capo_workspaces.types.enforced_policy_error_code.serialize_cbor(
                value["error_code"]
            )
        )
    if "error_message" in value:
        out["ErrorMessage"] = value["error_message"]
    return out


def deserialize_cbor(data: dict) -> WorkspaceEnforcedPolicyAssociation:
    out: WorkspaceEnforcedPolicyAssociation = {}  # type: ignore[typeddict-item]
    if data.get("PolicyId") is not None:
        out["policy_id"] = data["PolicyId"]
    else:
        out["policy_id"] = ""
    if data.get("SyncStatus") is not None:
        import capo_workspaces.types.enforced_policy_sync_status

        out["sync_status"] = (
            capo_workspaces.types.enforced_policy_sync_status.deserialize_cbor(
                data["SyncStatus"]
            )
        )
    if data.get("ErrorCode") is not None:
        import capo_workspaces.types.enforced_policy_error_code

        out["error_code"] = (
            capo_workspaces.types.enforced_policy_error_code.deserialize_cbor(
                data["ErrorCode"]
            )
        )
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    return out
