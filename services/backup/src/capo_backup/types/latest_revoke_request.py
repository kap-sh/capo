"""Generated from Smithy shape ``com.amazonaws.backup#LatestRevokeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.mpa_revoke_session_status
    import capo_backup.types.string
    import capo_backup.types.timestamp


class LatestRevokeRequest(TypedDict, closed=True):
    mpa_session_arn: NotRequired["capo_backup.types.string.string"]
    """<p>The ARN of the MPA session associated with this revoke request.</p>"""
    status: NotRequired[
        "capo_backup.types.mpa_revoke_session_status.MpaRevokeSessionStatus"
    ]
    """<p>The current status of the revoke request.</p>"""
    status_message: NotRequired["capo_backup.types.string.string"]
    """<p>A message describing the current status of the revoke request.</p>"""
    initiation_date: NotRequired["capo_backup.types.timestamp.timestamp"]
    """<p>The date and time when the revoke request was initiated.</p>"""
    expiry_date: NotRequired["capo_backup.types.timestamp.timestamp"]
    """<p>The date and time when the revoke request will expire.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LatestRevokeRequest:
    out: LatestRevokeRequest = {}  # type: ignore[typeddict-item]
    if data.get("MpaSessionArn") is not None:
        out["mpa_session_arn"] = data["MpaSessionArn"]
    if data.get("Status") is not None:
        import capo_backup.types.mpa_revoke_session_status

        out["status"] = capo_backup.types.mpa_revoke_session_status._deserialize_json(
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
