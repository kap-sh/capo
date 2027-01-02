"""Generated from Smithy shape ``com.amazonaws.ec2#CapacityReservationStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.capacity_reservation_id
    import capo_ec2.types.integer


class CapacityReservationStatus(TypedDict, closed=True):
    capacity_reservation_id: NotRequired[
        "capo_ec2.types.capacity_reservation_id.CapacityReservationId"
    ]
    """<p>The ID of the Capacity Reservation.</p>"""
    total_capacity: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The combined amount of <code>Available</code> and <code>Unavailable</code> capacity in the Capacity Reservation.</p>"""
    total_available_capacity: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The remaining capacity. Indicates the amount of resources that can be launched into the Capacity Reservation.</p>"""
    total_unavailable_capacity: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The used capacity. Indicates that the capacity is in use by resources that are running in the Capacity Reservation.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> CapacityReservationStatus:
    out: CapacityReservationStatus = {}  # type: ignore[typeddict-item]
    child_capacity_reservation_id = el.find("capacityReservationId")
    if child_capacity_reservation_id is not None:
        out["capacity_reservation_id"] = str(child_capacity_reservation_id.text or "")
    child_total_capacity = el.find("totalCapacity")
    if child_total_capacity is not None:
        out["total_capacity"] = int(child_total_capacity.text or "")
    child_total_available_capacity = el.find("totalAvailableCapacity")
    if child_total_available_capacity is not None:
        out["total_available_capacity"] = int(child_total_available_capacity.text or "")
    child_total_unavailable_capacity = el.find("totalUnavailableCapacity")
    if child_total_unavailable_capacity is not None:
        out["total_unavailable_capacity"] = int(
            child_total_unavailable_capacity.text or ""
        )
    return out
