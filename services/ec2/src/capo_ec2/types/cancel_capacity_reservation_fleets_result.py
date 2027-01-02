"""Generated from Smithy shape ``com.amazonaws.ec2#CancelCapacityReservationFleetsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.capacity_reservation_fleet_cancellation_state_set
    import capo_ec2.types.failed_capacity_reservation_fleet_cancellation_result_set


class CancelCapacityReservationFleetsResult(TypedDict, closed=True):
    successful_fleet_cancellations: NotRequired[
        "capo_ec2.types.capacity_reservation_fleet_cancellation_state_set.CapacityReservationFleetCancellationStateSet"
    ]
    """<p>Information about the Capacity Reservation Fleets that were successfully cancelled.</p>"""
    failed_fleet_cancellations: NotRequired[
        "capo_ec2.types.failed_capacity_reservation_fleet_cancellation_result_set.FailedCapacityReservationFleetCancellationResultSet"
    ]
    """<p>Information about the Capacity Reservation Fleets that could not be cancelled.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> CancelCapacityReservationFleetsResult:
    out: CancelCapacityReservationFleetsResult = {}  # type: ignore[typeddict-item]
    child_successful_fleet_cancellations = el.find("successfulFleetCancellationSet")
    if child_successful_fleet_cancellations is not None:
        import capo_ec2.types.capacity_reservation_fleet_cancellation_state_set

        out["successful_fleet_cancellations"] = (
            capo_ec2.types.capacity_reservation_fleet_cancellation_state_set._deserialize_ec2_query(
                child_successful_fleet_cancellations
            )
        )
    child_failed_fleet_cancellations = el.find("failedFleetCancellationSet")
    if child_failed_fleet_cancellations is not None:
        import capo_ec2.types.failed_capacity_reservation_fleet_cancellation_result_set

        out["failed_fleet_cancellations"] = (
            capo_ec2.types.failed_capacity_reservation_fleet_cancellation_result_set._deserialize_ec2_query(
                child_failed_fleet_cancellations
            )
        )
    return out
