"""Generated from Smithy shape ``com.amazonaws.securityhub#Member``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.account_id
    import capo_securityhub.types.non_empty_string
    import capo_securityhub.types.timestamp


class Member(TypedDict, closed=True):
    account_id: NotRequired["capo_securityhub.types.account_id.AccountId"]
    """<p>The Amazon Web Services account ID of the member account.</p>"""
    email: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The email address of the member account.</p>"""
    master_id: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>This is replaced by <code>AdministratorID</code>.</p> <p>The Amazon Web Services account ID of the Security Hub CSPM administrator account associated with this member account.</p>"""
    administrator_id: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The Amazon Web Services account ID of the Security Hub CSPM administrator account associated with this member account.</p>"""
    member_status: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The status of the relationship between the member account and its administrator account. </p> <p>The status can have one of the following values:</p> <ul> <li> <p> <code>Created</code> - Indicates that the administrator account added the member account, but has not yet invited the member account.</p> </li> <li> <p> <code>Invited</code> - Indicates that the administrator account invited the member account. The member account has not yet responded to the invitation.</p> </li> <li> <p> <code>Enabled</code> - Indicates that the member account is currently active. For manually invited member accounts, indicates that the member account accepted the invitation.</p> </li> <li> <p> <code>Removed</code> - Indicates that the administrator account disassociated the member account.</p> </li> <li> <p> <code>Resigned</code> - Indicates that the member account disassociated themselves from the administrator account.</p> </li> <li> <p> <code>Deleted</code> - Indicates that the administrator account deleted the member account.</p> </li> <li> <p> <code>AccountSuspended</code> - Indicates that an organization account was suspended from Amazon Web Services at the same time that the administrator account tried to enable the organization account as a member account.</p> </li> </ul>"""
    invited_at: NotRequired["capo_securityhub.types.timestamp.Timestamp"]
    """<p>A timestamp for the date and time when the invitation was sent to the member account.</p>"""
    updated_at: NotRequired["capo_securityhub.types.timestamp.Timestamp"]
    """<p>The timestamp for the date and time when the member account was updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Member:
    out: Member = {}  # type: ignore[typeddict-item]
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    if data.get("Email") is not None:
        out["email"] = data["Email"]
    if data.get("MasterId") is not None:
        out["master_id"] = data["MasterId"]
    if data.get("AdministratorId") is not None:
        out["administrator_id"] = data["AdministratorId"]
    if data.get("MemberStatus") is not None:
        out["member_status"] = data["MemberStatus"]
    if data.get("InvitedAt") is not None:
        import capo_securityhub.types.timestamp

        out["invited_at"] = capo_securityhub.types.timestamp._deserialize_json(
            data["InvitedAt"]
        )
    if data.get("UpdatedAt") is not None:
        import capo_securityhub.types.timestamp

        out["updated_at"] = capo_securityhub.types.timestamp._deserialize_json(
            data["UpdatedAt"]
        )
    return out
