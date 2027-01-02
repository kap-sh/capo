"""Generated from Smithy shape ``com.amazonaws.athena#CapacityReservationsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.capacity_reservation

CapacityReservationsList: TypeAlias = list[
    "capo_athena.types.capacity_reservation.CapacityReservation"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CapacityReservationsList:
    import capo_athena.types.capacity_reservation

    out: CapacityReservationsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_athena.types.capacity_reservation._deserialize_json(item))
    return out
