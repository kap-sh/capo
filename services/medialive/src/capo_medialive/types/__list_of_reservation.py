"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfReservation``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.reservation

__listOfReservation: TypeAlias = list["capo_medialive.types.reservation.Reservation"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfReservation:
    import capo_medialive.types.reservation

    out: __listOfReservation = []
    for item in data:
        if item is None:
            continue
        out.append(capo_medialive.types.reservation._deserialize_json(item))
    return out
