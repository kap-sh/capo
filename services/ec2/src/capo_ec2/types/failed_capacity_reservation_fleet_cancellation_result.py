"""Generated from Smithy shape ``com.amazonaws.ec2#FailedCapacityReservationFleetCancellationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.cancel_capacity_reservation_fleet_error
    import capo_ec2.types.capacity_reservation_fleet_id


class FailedCapacityReservationFleetCancellationResult(TypedDict, closed=True):
    capacity_reservation_fleet_id: NotRequired[
        "capo_ec2.types.capacity_reservation_fleet_id.CapacityReservationFleetId"
    ]
    """<p>The ID of the Capacity Reservation Fleet that could not be cancelled.</p>"""
    cancel_capacity_reservation_fleet_error: NotRequired[
        "capo_ec2.types.cancel_capacity_reservation_fleet_error.CancelCapacityReservationFleetError"
    ]
    """<p>Information about the Capacity Reservation Fleet cancellation error.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> FailedCapacityReservationFleetCancellationResult:
    out: FailedCapacityReservationFleetCancellationResult = {}  # type: ignore[typeddict-item]
    child_capacity_reservation_fleet_id = el.find("capacityReservationFleetId")
    if child_capacity_reservation_fleet_id is not None:
        out["capacity_reservation_fleet_id"] = str(
            child_capacity_reservation_fleet_id.text or ""
        )
    child_cancel_capacity_reservation_fleet_error = el.find(
        "cancelCapacityReservationFleetError"
    )
    if child_cancel_capacity_reservation_fleet_error is not None:
        import capo_ec2.types.cancel_capacity_reservation_fleet_error

        out["cancel_capacity_reservation_fleet_error"] = (
            capo_ec2.types.cancel_capacity_reservation_fleet_error._deserialize_ec2_query(
                child_cancel_capacity_reservation_fleet_error
            )
        )
    return out
