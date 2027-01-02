"""Generated from Smithy shape ``com.amazonaws.guardduty#User``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.account
    import capo_guardduty.types.string


class User(TypedDict, closed=True):
    name: NotRequired["capo_guardduty.types.string.String"]
    """<p>The name of the user.</p>"""
    uid: NotRequired["capo_guardduty.types.string.String"]
    """<p>The unique identifier of the user.</p>"""
    type: NotRequired["capo_guardduty.types.string.String"]
    """<p>The type of the user.</p>"""
    credential_uid: NotRequired["capo_guardduty.types.string.String"]
    """<p>The credentials of the user ID.</p>"""
    account: NotRequired["capo_guardduty.types.account.Account"]
    """<p>Contains information about the Amazon Web Services account within which the activity took place. This is not necessarily the account that owns the user identity.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> User:
    out: User = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("uid") is not None:
        out["uid"] = data["uid"]
    if data.get("type") is not None:
        out["type"] = data["type"]
    if data.get("credentialUid") is not None:
        out["credential_uid"] = data["credentialUid"]
    if data.get("account") is not None:
        import capo_guardduty.types.account

        out["account"] = capo_guardduty.types.account._deserialize_json(data["account"])
    return out
