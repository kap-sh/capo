"""Generated from Smithy shape ``com.amazonaws.chime#DisassociatePhoneNumberFromUserRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime.types.string


class DisassociatePhoneNumberFromUserRequest(TypedDict, closed=True):
    account_id: "capo_chime.types.string.String"
    """<p>The Amazon Chime account ID.</p>"""
    user_id: "capo_chime.types.string.String"
    """<p>The user ID.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DisassociatePhoneNumberFromUserRequest) -> dict:
    out: dict = {}
    return out
