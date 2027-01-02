"""Generated from Smithy shape ``com.amazonaws.medialive#DeleteReservationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string


class DeleteReservationRequest(TypedDict, closed=True):
    reservation_id: "capo_medialive.types.__string.__string"
    """Unique reservation ID, e.g. '1234567'"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteReservationRequest) -> dict:
    out: dict = {}
    return out
