"""Generated from Smithy shape ``com.amazonaws.athena#CancelCapacityReservationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_athena.types.capacity_reservation_name


class CancelCapacityReservationInput(TypedDict, closed=True):
    name: "capo_athena.types.capacity_reservation_name.CapacityReservationName"
    """<p>The name of the capacity reservation to cancel.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CancelCapacityReservationInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> CancelCapacityReservationInput:
    out: CancelCapacityReservationInput = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    return out
