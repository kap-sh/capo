"""Generated from Smithy shape ``com.amazonaws.account#ConfigurationRequestDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_account.types.iso_timestamp
    import capo_account.types.mpa_approval_team_arn
    import capo_account.types.mpa_session_arn
    import capo_account.types.operation
    import capo_account.types.protected_actions_version
    import capo_account.types.request_status


class ConfigurationRequestDetails(TypedDict, closed=True):
    current_team_session_arn: NotRequired[
        "capo_account.types.mpa_session_arn.MpaSessionArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the approval session for the team that was associated with the account when the request started. This member is omitted when the request enables multi-party approval.</p>"""
    new_team_session_arn: NotRequired[
        "capo_account.types.mpa_session_arn.MpaSessionArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the approval session for the requested team. This member is omitted for <code>DeleteMpaConfiguration</code>.</p>"""
    operation: NotRequired["capo_account.types.operation.Operation"]
    """<p>The operation that created the request, either <code>PutMpaConfiguration</code> or <code>DeleteMpaConfiguration</code>.</p>"""
    status: NotRequired["capo_account.types.request_status.RequestStatus"]
    """<p>The status of the configuration request. Valid values:</p> <ul> <li> <p> <code>PENDING</code>: The request is waiting for one or more approvals.</p> </li> <li> <p> <code>APPROVED</code>: The request received every required approval, and the change took effect.</p> </li> <li> <p> <code>FAILED</code> or <code>CANCELLED</code>: The request ended without the change taking effect.</p> </li> </ul>"""
    requested_team_arn: NotRequired[
        "capo_account.types.mpa_approval_team_arn.MpaApprovalTeamArn"
    ]
    """<p>For <code>PutMpaConfiguration</code>, the Amazon Resource Name (ARN) of the team that the request associates with the account. This member is omitted for <code>DeleteMpaConfiguration</code>.</p>"""
    requested_protected_actions_version: NotRequired[
        "capo_account.types.protected_actions_version.ProtectedActionsVersion"
    ]
    """<p>For <code>PutMpaConfiguration</code>, the version of protected actions that the request applies.</p>"""
    started_at: NotRequired["capo_account.types.iso_timestamp.IsoTimestamp"]
    """<p>The date and time when the request started, in ISO 8601 format.</p>"""
    completed_at: NotRequired["capo_account.types.iso_timestamp.IsoTimestamp"]
    """<p>The date and time when the request ended, in ISO 8601 format. This member is omitted while the request is pending.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ConfigurationRequestDetails) -> dict:
    out: dict = {}
    if "current_team_session_arn" in value:
        out["CurrentTeamSessionArn"] = value["current_team_session_arn"]
    if "new_team_session_arn" in value:
        out["NewTeamSessionArn"] = value["new_team_session_arn"]
    if "operation" in value:
        out["Operation"] = value["operation"]
    if "status" in value:
        out["Status"] = value["status"]
    if "requested_team_arn" in value:
        out["RequestedTeamArn"] = value["requested_team_arn"]
    if "requested_protected_actions_version" in value:
        out["RequestedProtectedActionsVersion"] = value[
            "requested_protected_actions_version"
        ]
    if "started_at" in value:
        import capo_account.types.iso_timestamp

        out["StartedAt"] = capo_account.types.iso_timestamp.serialize_json(
            value["started_at"]
        )
    if "completed_at" in value:
        import capo_account.types.iso_timestamp

        out["CompletedAt"] = capo_account.types.iso_timestamp.serialize_json(
            value["completed_at"]
        )
    return out


def deserialize_json(data: dict) -> ConfigurationRequestDetails:
    out: ConfigurationRequestDetails = {}  # type: ignore[typeddict-item]
    if data.get("CurrentTeamSessionArn") is not None:
        out["current_team_session_arn"] = data["CurrentTeamSessionArn"]
    if data.get("NewTeamSessionArn") is not None:
        out["new_team_session_arn"] = data["NewTeamSessionArn"]
    if data.get("Operation") is not None:
        out["operation"] = data["Operation"]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    if data.get("RequestedTeamArn") is not None:
        out["requested_team_arn"] = data["RequestedTeamArn"]
    if data.get("RequestedProtectedActionsVersion") is not None:
        out["requested_protected_actions_version"] = data[
            "RequestedProtectedActionsVersion"
        ]
    if data.get("StartedAt") is not None:
        import capo_account.types.iso_timestamp

        out["started_at"] = capo_account.types.iso_timestamp.deserialize_json(
            data["StartedAt"]
        )
    if data.get("CompletedAt") is not None:
        import capo_account.types.iso_timestamp

        out["completed_at"] = capo_account.types.iso_timestamp.deserialize_json(
            data["CompletedAt"]
        )
    return out
