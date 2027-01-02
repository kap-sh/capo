"""Generated from Smithy shape ``com.amazonaws.securityhub#Invitation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.account_id
    import capo_securityhub.types.non_empty_string
    import capo_securityhub.types.timestamp


class Invitation(TypedDict, closed=True):
    account_id: NotRequired["capo_securityhub.types.account_id.AccountId"]
    """<p>The account ID of the Security Hub CSPM administrator account that the invitation was sent from.</p>"""
    invitation_id: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The ID of the invitation sent to the member account.</p>"""
    invited_at: NotRequired["capo_securityhub.types.timestamp.Timestamp"]
    """<p>The timestamp of when the invitation was sent.</p>"""
    member_status: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The current status of the association between the member and administrator accounts.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Invitation:
    out: Invitation = {}  # type: ignore[typeddict-item]
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    if data.get("InvitationId") is not None:
        out["invitation_id"] = data["InvitationId"]
    if data.get("InvitedAt") is not None:
        import capo_securityhub.types.timestamp

        out["invited_at"] = capo_securityhub.types.timestamp._deserialize_json(
            data["InvitedAt"]
        )
    if data.get("MemberStatus") is not None:
        out["member_status"] = data["MemberStatus"]
    return out
