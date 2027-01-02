"""Generated from Smithy shape ``com.amazonaws.ec2#CapacityReservationTargetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string


class CapacityReservationTargetResponse(TypedDict, closed=True):
    capacity_reservation_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the targeted Capacity Reservation.</p>"""
    capacity_reservation_resource_group_arn: NotRequired["capo_ec2.types.string.String"]
    """<p>The ARN of the targeted Capacity Reservation group.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> CapacityReservationTargetResponse:
    out: CapacityReservationTargetResponse = {}  # type: ignore[typeddict-item]
    child_capacity_reservation_id = el.find("capacityReservationId")
    if child_capacity_reservation_id is not None:
        out["capacity_reservation_id"] = str(child_capacity_reservation_id.text or "")
    child_capacity_reservation_resource_group_arn = el.find(
        "capacityReservationResourceGroupArn"
    )
    if child_capacity_reservation_resource_group_arn is not None:
        out["capacity_reservation_resource_group_arn"] = str(
            child_capacity_reservation_resource_group_arn.text or ""
        )
    return out
