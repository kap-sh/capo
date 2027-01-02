"""Generated from Smithy shape ``com.amazonaws.chime#ResetPersonalPINRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime.types.non_empty_string


class ResetPersonalPINRequest(TypedDict, closed=True):
    account_id: "capo_chime.types.non_empty_string.NonEmptyString"
    """<p>The Amazon Chime account ID.</p>"""
    user_id: "capo_chime.types.non_empty_string.NonEmptyString"
    """<p>The user ID.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ResetPersonalPINRequest) -> dict:
    out: dict = {}
    return out
