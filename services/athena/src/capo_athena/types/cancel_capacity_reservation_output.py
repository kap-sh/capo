"""Generated from Smithy shape ``com.amazonaws.athena#CancelCapacityReservationOutput``."""

from typing_extensions import TypedDict


class CancelCapacityReservationOutput(TypedDict, closed=True):
    pass


# --- restJson1 ser/de ---
def serialize_json(value: CancelCapacityReservationOutput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> CancelCapacityReservationOutput:
    out: CancelCapacityReservationOutput = {}  # type: ignore[typeddict-item]
    return out
