"""Generated from Smithy shape ``com.amazonaws.mediaconnect#__listOfReservation``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.reservation

__listOfReservation: TypeAlias = list["capo_mediaconnect.types.reservation.Reservation"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfReservation:
    import capo_mediaconnect.types.reservation

    out: __listOfReservation = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediaconnect.types.reservation._deserialize_json(item))
    return out
