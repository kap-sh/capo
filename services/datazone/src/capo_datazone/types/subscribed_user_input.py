"""Generated from Smithy shape ``com.amazonaws.datazone#SubscribedUserInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.user_profile_id


class SubscribedUserInput(TypedDict, closed=True):
    identifier: NotRequired["capo_datazone.types.user_profile_id.UserProfileId"]
    """<p>The ID of the subscribed user.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SubscribedUserInput) -> dict:
    out: dict = {}
    if "identifier" in value:
        out["identifier"] = value["identifier"]
    return out
