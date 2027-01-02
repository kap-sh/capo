"""Generated from Smithy shape ``com.amazonaws.ec2#CapacityBlockStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.capacity_block_id
    import capo_ec2.types.capacity_block_interconnect_status
    import capo_ec2.types.capacity_reservation_status_set
    import capo_ec2.types.integer


class CapacityBlockStatus(TypedDict, closed=True):
    capacity_block_id: NotRequired["capo_ec2.types.capacity_block_id.CapacityBlockId"]
    """<p>The ID of the Capacity Block.</p>"""
    interconnect_status: NotRequired[
        "capo_ec2.types.capacity_block_interconnect_status.CapacityBlockInterconnectStatus"
    ]
    """<p>The status of the high-bandwidth accelerator interconnect. Possible states include:</p> <ul> <li> <p> <code>ok</code> the accelerator interconnect is healthy.</p> </li> <li> <p> <code>impaired</code> - accelerator interconnect communication is impaired.</p> </li> <li> <p> <code>insufficient-data</code> - insufficient data to determine accelerator interconnect status.</p> </li> </ul>"""
    total_capacity: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The combined amount of <code>Available</code> and <code>Unavailable</code> capacity in the Capacity Block.</p>"""
    total_available_capacity: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The remaining capacity. Indicates the number of resources that can be launched into the Capacity Block.</p>"""
    total_unavailable_capacity: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The unavailable capacity. Indicates the instance capacity that is unavailable for use due to a system status check failure.</p>"""
    capacity_reservation_statuses: NotRequired[
        "capo_ec2.types.capacity_reservation_status_set.CapacityReservationStatusSet"
    ]
    """<p>The availability of capacity for the Capacity Block reservations.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> CapacityBlockStatus:
    out: CapacityBlockStatus = {}  # type: ignore[typeddict-item]
    child_capacity_block_id = el.find("capacityBlockId")
    if child_capacity_block_id is not None:
        out["capacity_block_id"] = str(child_capacity_block_id.text or "")
    child_interconnect_status = el.find("interconnectStatus")
    if child_interconnect_status is not None:
        import capo_ec2.types.capacity_block_interconnect_status

        out["interconnect_status"] = (
            capo_ec2.types.capacity_block_interconnect_status._deserialize_ec2_query(
                child_interconnect_status
            )
        )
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
    child_capacity_reservation_statuses = el.find("capacityReservationStatusSet")
    if child_capacity_reservation_statuses is not None:
        import capo_ec2.types.capacity_reservation_status_set

        out["capacity_reservation_statuses"] = (
            capo_ec2.types.capacity_reservation_status_set._deserialize_ec2_query(
                child_capacity_reservation_statuses
            )
        )
    return out
