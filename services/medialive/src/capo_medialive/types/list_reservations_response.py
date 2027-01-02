"""Generated from Smithy shape ``com.amazonaws.medialive#ListReservationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of_reservation
    import capo_medialive.types.__string


class ListReservationsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_medialive.types.__string.__string"]
    """Token to retrieve the next page of results"""
    reservations: NotRequired[
        "capo_medialive.types.__list_of_reservation.__listOfReservation"
    ]
    """List of reservations"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListReservationsResponse:
    out: ListReservationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("reservations") is not None:
        import capo_medialive.types.__list_of_reservation

        out["reservations"] = (
            capo_medialive.types.__list_of_reservation._deserialize_json(
                data["reservations"]
            )
        )
    return out
