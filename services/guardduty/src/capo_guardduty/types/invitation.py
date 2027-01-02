"""Generated from Smithy shape ``com.amazonaws.guardduty#Invitation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.account_id
    import capo_guardduty.types.string


class Invitation(TypedDict, closed=True):
    account_id: NotRequired["capo_guardduty.types.account_id.AccountId"]
    """<p>The ID of the account that the invitation was sent from.</p>"""
    invitation_id: NotRequired["capo_guardduty.types.string.String"]
    """<p>The ID of the invitation. This value is used to validate the inviter account to the member account.</p>"""
    relationship_status: NotRequired["capo_guardduty.types.string.String"]
    """<p>The status of the relationship between the inviter and invitee accounts.</p>"""
    invited_at: NotRequired["capo_guardduty.types.string.String"]
    """<p>The timestamp when the invitation was sent.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Invitation:
    out: Invitation = {}  # type: ignore[typeddict-item]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("invitationId") is not None:
        out["invitation_id"] = data["invitationId"]
    if data.get("relationshipStatus") is not None:
        out["relationship_status"] = data["relationshipStatus"]
    if data.get("invitedAt") is not None:
        out["invited_at"] = data["invitedAt"]
    return out
