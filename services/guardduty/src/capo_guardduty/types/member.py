"""Generated from Smithy shape ``com.amazonaws.guardduty#Member``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.account_id
    import capo_guardduty.types.detector_id
    import capo_guardduty.types.email
    import capo_guardduty.types.string


class Member(TypedDict, closed=True):
    account_id: NotRequired["capo_guardduty.types.account_id.AccountId"]
    """<p>The ID of the member account.</p>"""
    detector_id: NotRequired["capo_guardduty.types.detector_id.DetectorId"]
    """<p>The detector ID of the member account.</p>"""
    master_id: NotRequired["capo_guardduty.types.string.String"]
    """<p>The administrator account ID.</p>"""
    email: NotRequired["capo_guardduty.types.email.Email"]
    """<p>The email address of the member account.</p>"""
    relationship_status: NotRequired["capo_guardduty.types.string.String"]
    """<p>The status of the relationship between the member and the administrator.</p>"""
    invited_at: NotRequired["capo_guardduty.types.string.String"]
    """<p>The timestamp when the invitation was sent.</p>"""
    updated_at: NotRequired["capo_guardduty.types.string.String"]
    """<p>The last-updated timestamp of the member.</p>"""
    administrator_id: NotRequired["capo_guardduty.types.string.String"]
    """<p>The administrator account ID.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Member:
    out: Member = {}  # type: ignore[typeddict-item]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("detectorId") is not None:
        out["detector_id"] = data["detectorId"]
    if data.get("masterId") is not None:
        out["master_id"] = data["masterId"]
    if data.get("email") is not None:
        out["email"] = data["email"]
    if data.get("relationshipStatus") is not None:
        out["relationship_status"] = data["relationshipStatus"]
    if data.get("invitedAt") is not None:
        out["invited_at"] = data["invitedAt"]
    if data.get("updatedAt") is not None:
        out["updated_at"] = data["updatedAt"]
    if data.get("administratorId") is not None:
        out["administrator_id"] = data["administratorId"]
    return out


def _redact_sensitive(value: Member) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "email" in value:
        out["email"] = "*** Sensitive Data Redacted ***"
    return out
