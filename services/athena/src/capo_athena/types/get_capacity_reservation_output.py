"""Generated from Smithy shape ``com.amazonaws.athena#GetCapacityReservationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_athena.errors import DeserializationError

if TYPE_CHECKING:
    import capo_athena.types.capacity_reservation


class GetCapacityReservationOutput(TypedDict, closed=True):
    capacity_reservation: "capo_athena.types.capacity_reservation.CapacityReservation"
    """<p>The requested capacity reservation structure.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetCapacityReservationOutput:
    out: GetCapacityReservationOutput = {}  # type: ignore[typeddict-item]
    if data.get("CapacityReservation") is not None:
        import capo_athena.types.capacity_reservation

        out["capacity_reservation"] = (
            capo_athena.types.capacity_reservation._deserialize_json(
                data["CapacityReservation"]
            )
        )
    else:
        raise DeserializationError(
            "GetCapacityReservationOutput.capacity_reservation required"
        )
    return out
