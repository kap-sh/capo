"""Generated from Smithy shape ``com.amazonaws.chime#LogoutUserRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime.types.non_empty_string


class LogoutUserRequest(TypedDict, closed=True):
    account_id: "capo_chime.types.non_empty_string.NonEmptyString"
    """<p>The Amazon Chime account ID.</p>"""
    user_id: "capo_chime.types.non_empty_string.NonEmptyString"
    """<p>The user ID.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: LogoutUserRequest) -> dict:
    out: dict = {}
    return out
