"""Generated from Smithy shape ``com.amazonaws.guardduty#Account``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.string


class Account(TypedDict, closed=True):
    uid: NotRequired["capo_guardduty.types.string.String"]
    """<p>The Amazon Web Services account ID within which the activity took place. This may differ from the account that owns the user identity.</p>"""
    name: NotRequired["capo_guardduty.types.string.String"]
    """<p>Name of the member's Amazon Web Services account.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Account:
    out: Account = {}  # type: ignore[typeddict-item]
    if data.get("uid") is not None:
        out["uid"] = data["uid"]
    if data.get("account") is not None:
        out["name"] = data["account"]
    return out
