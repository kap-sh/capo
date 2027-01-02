"""Generated from Smithy shape ``com.amazonaws.backup#LatestMpaApprovalTeamUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.arn
    import capo_backup.types.mpa_session_status
    import capo_backup.types.string
    import capo_backup.types.timestamp


class LatestMpaApprovalTeamUpdate(TypedDict, closed=True):
    mpa_session_arn: NotRequired["capo_backup.types.arn.ARN"]
    """<p>The ARN of the MPA session associated with this update.</p>"""
    status: NotRequired["capo_backup.types.mpa_session_status.MpaSessionStatus"]
    """<p>The current status of the MPA approval team update.</p>"""
    status_message: NotRequired["capo_backup.types.string.string"]
    """<p>A message describing the current status of the MPA approval team update.</p>"""
    initiation_date: NotRequired["capo_backup.types.timestamp.timestamp"]
    """<p>The date and time when the MPA approval team update was initiated.</p>"""
    expiry_date: NotRequired["capo_backup.types.timestamp.timestamp"]
    """<p>The date and time when the MPA approval team update will expire.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LatestMpaApprovalTeamUpdate:
    out: LatestMpaApprovalTeamUpdate = {}  # type: ignore[typeddict-item]
    if data.get("MpaSessionArn") is not None:
        out["mpa_session_arn"] = data["MpaSessionArn"]
    if data.get("Status") is not None:
        import capo_backup.types.mpa_session_status

        out["status"] = capo_backup.types.mpa_session_status._deserialize_json(
            data["Status"]
        )
    if data.get("StatusMessage") is not None:
        out["status_message"] = data["StatusMessage"]
    if data.get("InitiationDate") is not None:
        import capo_backup.types.timestamp

        out["initiation_date"] = capo_backup.types.timestamp._deserialize_json(
            data["InitiationDate"]
        )
    if data.get("ExpiryDate") is not None:
        import capo_backup.types.timestamp

        out["expiry_date"] = capo_backup.types.timestamp._deserialize_json(
            data["ExpiryDate"]
        )
    return out
