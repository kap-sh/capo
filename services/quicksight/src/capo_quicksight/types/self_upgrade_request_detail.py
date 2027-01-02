"""Generated from Smithy shape ``com.amazonaws.quicksight#SelfUpgradeRequestDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.long
    import capo_quicksight.types.self_upgrade_request_status
    import capo_quicksight.types.string
    import capo_quicksight.types.user_name
    import capo_quicksight.types.user_role


class SelfUpgradeRequestDetail(TypedDict, closed=True):
    upgrade_request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The ID of the self-upgrade request.</p>"""
    user_name: NotRequired["capo_quicksight.types.user_name.UserName"]
    """<p>The username of the user who initiated the self-upgrade request.</p>"""
    original_role: NotRequired["capo_quicksight.types.user_role.UserRole"]
    """<p>The original role of the user before the upgrade.</p>"""
    requested_role: NotRequired["capo_quicksight.types.user_role.UserRole"]
    """<p>The role that the user is requesting to upgrade to.</p>"""
    request_note: NotRequired["capo_quicksight.types.string.String"]
    """<p>An optional note explaining the reason for the self-upgrade request.</p>"""
    creation_time: "capo_quicksight.types.long.Long"
    """<p>The time when the self-upgrade request was created.</p>"""
    request_status: NotRequired[
        "capo_quicksight.types.self_upgrade_request_status.SelfUpgradeRequestStatus"
    ]
    """<p>The status of the self-upgrade request.</p>"""
    last_update_attempt_time: "capo_quicksight.types.long.Long"
    """<p>The time of the last update attempt for the self-upgrade request.</p>"""
    last_update_failure_reason: NotRequired["capo_quicksight.types.string.String"]
    """<p>The reason for the last update failure, if applicable.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SelfUpgradeRequestDetail:
    out: SelfUpgradeRequestDetail = {}  # type: ignore[typeddict-item]
    if data.get("UpgradeRequestId") is not None:
        out["upgrade_request_id"] = data["UpgradeRequestId"]
    if data.get("UserName") is not None:
        out["user_name"] = data["UserName"]
    if data.get("OriginalRole") is not None:
        import capo_quicksight.types.user_role

        out["original_role"] = capo_quicksight.types.user_role._deserialize_json(
            data["OriginalRole"]
        )
    if data.get("RequestedRole") is not None:
        import capo_quicksight.types.user_role

        out["requested_role"] = capo_quicksight.types.user_role._deserialize_json(
            data["RequestedRole"]
        )
    if data.get("RequestNote") is not None:
        out["request_note"] = data["RequestNote"]
    if data.get("CreationTime") is not None:
        out["creation_time"] = data["CreationTime"]
    else:
        out["creation_time"] = 0
    if data.get("RequestStatus") is not None:
        import capo_quicksight.types.self_upgrade_request_status

        out["request_status"] = (
            capo_quicksight.types.self_upgrade_request_status._deserialize_json(
                data["RequestStatus"]
            )
        )
    if data.get("lastUpdateAttemptTime") is not None:
        out["last_update_attempt_time"] = data["lastUpdateAttemptTime"]
    else:
        out["last_update_attempt_time"] = 0
    if data.get("lastUpdateFailureReason") is not None:
        out["last_update_failure_reason"] = data["lastUpdateFailureReason"]
    return out
