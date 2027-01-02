"""Generated from Smithy shape ``com.amazonaws.medialive#UpdateReservationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.reservation


class UpdateReservationResponse(TypedDict, closed=True):
    reservation: NotRequired["capo_medialive.types.reservation.Reservation"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateReservationResponse:
    out: UpdateReservationResponse = {}  # type: ignore[typeddict-item]
    if data.get("reservation") is not None:
        import capo_medialive.types.reservation

        out["reservation"] = capo_medialive.types.reservation._deserialize_json(
            data["reservation"]
        )
    return out
