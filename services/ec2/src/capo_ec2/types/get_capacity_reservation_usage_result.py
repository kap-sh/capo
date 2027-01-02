"""Generated from Smithy shape ``com.amazonaws.ec2#GetCapacityReservationUsageResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boxed_boolean
    import capo_ec2.types.capacity_reservation_state
    import capo_ec2.types.instance_usage_set
    import capo_ec2.types.integer
    import capo_ec2.types.interruptible_capacity_allocation
    import capo_ec2.types.interruption_info
    import capo_ec2.types.string


class GetCapacityReservationUsageResult(TypedDict, closed=True):
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""
    capacity_reservation_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Capacity Reservation.</p>"""
    instance_type: NotRequired["capo_ec2.types.string.String"]
    """<p>The type of instance for which the Capacity Reservation reserves capacity.</p>"""
    total_instance_count: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The number of instances for which the Capacity Reservation reserves capacity.</p>"""
    available_instance_count: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The remaining capacity. Indicates the number of instances that can be launched in the Capacity Reservation.</p>"""
    state: NotRequired[
        "capo_ec2.types.capacity_reservation_state.CapacityReservationState"
    ]
    """<p>The current state of the Capacity Reservation. A Capacity Reservation can be in one of the following states:</p> <ul> <li> <p> <code>active</code> - The capacity is available for use.</p> </li> <li> <p> <code>expired</code> - The Capacity Reservation expired automatically at the date and time specified in your reservation request. The reserved capacity is no longer available for your use.</p> </li> <li> <p> <code>cancelled</code> - The Capacity Reservation was canceled. The reserved capacity is no longer available for your use.</p> </li> <li> <p> <code>pending</code> - The Capacity Reservation request was successful but the capacity provisioning is still pending.</p> </li> <li> <p> <code>failed</code> - The Capacity Reservation request has failed. A request can fail due to request parameters that are not valid, capacity constraints, or instance limit constraints. You can view a failed request for 60 minutes.</p> </li> <li> <p> <code>scheduled</code> - (<i>Future-dated Capacity Reservations</i>) The future-dated Capacity Reservation request was approved and the Capacity Reservation is scheduled for delivery on the requested start date.</p> </li> <li> <p> <code>payment-pending</code> - (<i>Capacity Blocks</i>) The upfront payment has not been processed yet.</p> </li> <li> <p> <code>payment-failed</code> - (<i>Capacity Blocks</i>) The upfront payment was not processed in the 12-hour time frame. Your Capacity Block was released.</p> </li> <li> <p> <code>assessing</code> - (<i>Future-dated Capacity Reservations</i>) Amazon EC2 is assessing your request for a future-dated Capacity Reservation.</p> </li> <li> <p> <code>delayed</code> - (<i>Future-dated Capacity Reservations</i>) Amazon EC2 encountered a delay in provisioning the requested future-dated Capacity Reservation. Amazon EC2 is unable to deliver the requested capacity by the requested start date and time.</p> </li> <li> <p> <code>unsupported</code> - (<i>Future-dated Capacity Reservations</i>) Amazon EC2 can't support the future-dated Capacity Reservation request due to capacity constraints. You can view unsupported requests for 30 days. The Capacity Reservation will not be delivered.</p> </li> <li> <p> <code>cancelling</code> - (<i>Future-dated Capacity Reservations</i>) The Capacity Reservation is being cancelled. Capacity has been released but charges continue for the commitment wind-down period. The reservation transitions to <code>cancelled</code> when the wind-down completes.</p> </li> </ul>"""
    instance_usages: NotRequired["capo_ec2.types.instance_usage_set.InstanceUsageSet"]
    """<p>Information about the Capacity Reservation usage.</p>"""
    interruptible: NotRequired["capo_ec2.types.boxed_boolean.BoxedBoolean"]
    """<p> Indicates whether the Capacity Reservation is interruptible, meaning instances may be terminated when the owner reclaims capacity. </p>"""
    interruptible_capacity_allocation: NotRequired[
        "capo_ec2.types.interruptible_capacity_allocation.InterruptibleCapacityAllocation"
    ]
    """<p> Information about the capacity allocated to the interruptible Capacity Reservation, including instance counts and allocation status. </p>"""
    interruption_info: NotRequired["capo_ec2.types.interruption_info.InterruptionInfo"]
    """<p> Details about the interruption configuration and source reservation for interruptible Capacity Reservations. </p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> GetCapacityReservationUsageResult:
    out: GetCapacityReservationUsageResult = {}  # type: ignore[typeddict-item]
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    child_capacity_reservation_id = el.find("capacityReservationId")
    if child_capacity_reservation_id is not None:
        out["capacity_reservation_id"] = str(child_capacity_reservation_id.text or "")
    child_instance_type = el.find("instanceType")
    if child_instance_type is not None:
        out["instance_type"] = str(child_instance_type.text or "")
    child_total_instance_count = el.find("totalInstanceCount")
    if child_total_instance_count is not None:
        out["total_instance_count"] = int(child_total_instance_count.text or "")
    child_available_instance_count = el.find("availableInstanceCount")
    if child_available_instance_count is not None:
        out["available_instance_count"] = int(child_available_instance_count.text or "")
    child_state = el.find("state")
    if child_state is not None:
        import capo_ec2.types.capacity_reservation_state

        out["state"] = capo_ec2.types.capacity_reservation_state._deserialize_ec2_query(
            child_state
        )
    child_instance_usages = el.find("instanceUsageSet")
    if child_instance_usages is not None:
        import capo_ec2.types.instance_usage_set

        out["instance_usages"] = (
            capo_ec2.types.instance_usage_set._deserialize_ec2_query(
                child_instance_usages
            )
        )
    child_interruptible = el.find("interruptible")
    if child_interruptible is not None:
        out["interruptible"] = (child_interruptible.text or "").lower() == "true"
    child_interruptible_capacity_allocation = el.find("interruptibleCapacityAllocation")
    if child_interruptible_capacity_allocation is not None:
        import capo_ec2.types.interruptible_capacity_allocation

        out["interruptible_capacity_allocation"] = (
            capo_ec2.types.interruptible_capacity_allocation._deserialize_ec2_query(
                child_interruptible_capacity_allocation
            )
        )
    child_interruption_info = el.find("interruptionInfo")
    if child_interruption_info is not None:
        import capo_ec2.types.interruption_info

        out["interruption_info"] = (
            capo_ec2.types.interruption_info._deserialize_ec2_query(
                child_interruption_info
            )
        )
    return out
