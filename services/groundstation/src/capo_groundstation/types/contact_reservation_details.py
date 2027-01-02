"""Generated from Smithy shape ``com.amazonaws.groundstation#ContactReservationDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_groundstation.types.uuid


class ContactReservationDetails(TypedDict, closed=True):
    contact_id: NotRequired["capo_groundstation.types.uuid.Uuid"]
    """<p>UUID of a contact.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ContactReservationDetails:
    out: ContactReservationDetails = {}  # type: ignore[typeddict-item]
    if data.get("contactId") is not None:
        out["contact_id"] = data["contactId"]
    return out
