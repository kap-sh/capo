"""Generated from Smithy shape ``com.amazonaws.groundstation#CancelContactRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_groundstation.types.uuid


class CancelContactRequest(TypedDict, closed=True):
    contact_id: "capo_groundstation.types.uuid.Uuid"
    """<p>UUID of a contact.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CancelContactRequest) -> dict:
    out: dict = {}
    return out
