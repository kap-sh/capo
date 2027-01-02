"""Generated from Smithy shape ``com.amazonaws.ec2#InterruptibleCapacityAllocation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.integer
    import capo_ec2.types.interruptible_capacity_reservation_allocation_status
    import capo_ec2.types.interruption_type
    import capo_ec2.types.string
    import capo_ec2.types.zero_size_preference


class InterruptibleCapacityAllocation(TypedDict, closed=True):
    instance_count: NotRequired["capo_ec2.types.integer.Integer"]
    """<p> The current number of instances allocated to the interruptible reservation. </p>"""
    target_instance_count: NotRequired["capo_ec2.types.integer.Integer"]
    """<p> After your modify request, the requested number of instances allocated to interruptible reservation. </p>"""
    status: NotRequired[
        "capo_ec2.types.interruptible_capacity_reservation_allocation_status.InterruptibleCapacityReservationAllocationStatus"
    ]
    """<p> The current status of the allocation (updating during reclamation, active when complete). </p>"""
    interruptible_capacity_reservation_id: NotRequired["capo_ec2.types.string.String"]
    """<p> The ID of the interruptible Capacity Reservation created from the allocation. </p>"""
    interruption_type: NotRequired["capo_ec2.types.interruption_type.InterruptionType"]
    """<p> The type of interruption policy applied to the interruptible reservation. </p>"""
    zero_size_preference: NotRequired[
        "capo_ec2.types.zero_size_preference.ZeroSizePreference"
    ]
    """<p> Specifies how Amazon EC2 handles the interruptible Capacity Reservation when you reduce its allocation to zero instances. A value of <code>retain</code> keeps the interruptible Capacity Reservation active at zero capacity so that you can allocate instances to it again later. A value of <code>default</code> cancels the interruptible Capacity Reservation and returns the capacity to your source Capacity Reservation. </p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> InterruptibleCapacityAllocation:
    out: InterruptibleCapacityAllocation = {}  # type: ignore[typeddict-item]
    child_instance_count = el.find("instanceCount")
    if child_instance_count is not None:
        out["instance_count"] = int(child_instance_count.text or "")
    child_target_instance_count = el.find("targetInstanceCount")
    if child_target_instance_count is not None:
        out["target_instance_count"] = int(child_target_instance_count.text or "")
    child_status = el.find("status")
    if child_status is not None:
        import capo_ec2.types.interruptible_capacity_reservation_allocation_status

        out["status"] = (
            capo_ec2.types.interruptible_capacity_reservation_allocation_status._deserialize_ec2_query(
                child_status
            )
        )
    child_interruptible_capacity_reservation_id = el.find(
        "interruptibleCapacityReservationId"
    )
    if child_interruptible_capacity_reservation_id is not None:
        out["interruptible_capacity_reservation_id"] = str(
            child_interruptible_capacity_reservation_id.text or ""
        )
    child_interruption_type = el.find("interruptionType")
    if child_interruption_type is not None:
        import capo_ec2.types.interruption_type

        out["interruption_type"] = (
            capo_ec2.types.interruption_type._deserialize_ec2_query(
                child_interruption_type
            )
        )
    child_zero_size_preference = el.find("zeroSizePreference")
    if child_zero_size_preference is not None:
        import capo_ec2.types.zero_size_preference

        out["zero_size_preference"] = (
            capo_ec2.types.zero_size_preference._deserialize_ec2_query(
                child_zero_size_preference
            )
        )
    return out
