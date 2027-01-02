"""Generated from Smithy shape ``com.amazonaws.rds#CreateDBCapacityReservationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_capacity_reservation


class CreateDBCapacityReservationResponse(TypedDict, closed=True):
    db_capacity_reservation: NotRequired[
        "capo_rds.types.db_capacity_reservation.DBCapacityReservation"
    ]
    """<p>Contains the details of the newly created DB capacity reservation.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CreateDBCapacityReservationResponse:
    out: CreateDBCapacityReservationResponse = {}  # type: ignore[typeddict-item]
    child_db_capacity_reservation = el.find("DBCapacityReservation")
    if child_db_capacity_reservation is not None:
        import capo_rds.types.db_capacity_reservation

        out["db_capacity_reservation"] = (
            capo_rds.types.db_capacity_reservation._deserialize_query(
                child_db_capacity_reservation
            )
        )
    return out
