"""Generated from Smithy shape ``com.amazonaws.athena#CapacityReservationStatus``."""

from typing import Literal, TypeAlias, cast

CapacityReservationStatus: TypeAlias = Literal[
    "PENDING",
    "ACTIVE",
    "CANCELLING",
    "CANCELLED",
    "FAILED",
    "UPDATE_PENDING",
]


# --- restJson1 ser/de ---
def serialize_json(value: CapacityReservationStatus) -> str:
    return value


def deserialize_json(data: str) -> CapacityReservationStatus:
    return cast(CapacityReservationStatus, data)
