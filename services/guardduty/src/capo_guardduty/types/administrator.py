"""Generated from Smithy shape ``com.amazonaws.guardduty#Administrator``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.account_id
    import capo_guardduty.types.string


class Administrator(TypedDict, closed=True):
    account_id: NotRequired["capo_guardduty.types.account_id.AccountId"]
    """<p>The ID of the account used as the administrator account.</p>"""
    invitation_id: NotRequired["capo_guardduty.types.string.String"]
    """<p>The value that is used to validate the administrator account to the member account.</p>"""
    relationship_status: NotRequired["capo_guardduty.types.string.String"]
    """<p>The status of the relationship between the administrator and member accounts.</p>"""
    invited_at: NotRequired["capo_guardduty.types.string.String"]
    """<p>The timestamp when the invitation was sent.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Administrator:
    out: Administrator = {}  # type: ignore[typeddict-item]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("invitationId") is not None:
        out["invitation_id"] = data["invitationId"]
    if data.get("relationshipStatus") is not None:
        out["relationship_status"] = data["relationshipStatus"]
    if data.get("invitedAt") is not None:
        out["invited_at"] = data["invitedAt"]
    return out
