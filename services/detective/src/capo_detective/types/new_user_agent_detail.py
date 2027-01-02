"""Generated from Smithy shape ``com.amazonaws.detective#NewUserAgentDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_detective.types.is_new_for_entire_account
    import capo_detective.types.user_agent


class NewUserAgentDetail(TypedDict, closed=True):
    user_agent: NotRequired["capo_detective.types.user_agent.UserAgent"]
    """<p>New user agent which accessed the resource.</p>"""
    is_new_for_entire_account: (
        "capo_detective.types.is_new_for_entire_account.IsNewForEntireAccount"
    )
    """<p>Checks if the user agent is new for the entire account.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NewUserAgentDetail:
    out: NewUserAgentDetail = {}  # type: ignore[typeddict-item]
    if data.get("UserAgent") is not None:
        out["user_agent"] = data["UserAgent"]
    if data.get("IsNewForEntireAccount") is not None:
        out["is_new_for_entire_account"] = data["IsNewForEntireAccount"]
    else:
        out["is_new_for_entire_account"] = False
    return out
