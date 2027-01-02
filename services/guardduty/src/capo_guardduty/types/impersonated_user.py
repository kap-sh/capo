"""Generated from Smithy shape ``com.amazonaws.guardduty#ImpersonatedUser``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.groups
    import capo_guardduty.types.string


class ImpersonatedUser(TypedDict, closed=True):
    username: NotRequired["capo_guardduty.types.string.String"]
    """<p>Information about the <code>username</code> that was being impersonated.</p>"""
    groups: NotRequired["capo_guardduty.types.groups.Groups"]
    """<p>The <code>group</code> to which the user name belongs.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ImpersonatedUser:
    out: ImpersonatedUser = {}  # type: ignore[typeddict-item]
    if data.get("username") is not None:
        out["username"] = data["username"]
    if data.get("groups") is not None:
        import capo_guardduty.types.groups

        out["groups"] = capo_guardduty.types.groups._deserialize_json(data["groups"])
    return out
