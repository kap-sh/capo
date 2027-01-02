"""Generated from Smithy shape ``com.amazonaws.ec2#FleetCapacityReservationTargetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.capacity_reservation_id_set
    import capo_ec2.types.capacity_reservation_resource_group_arn_set


class FleetCapacityReservationTargetRequest(TypedDict, closed=True):
    capacity_reservation_ids: NotRequired[
        "capo_ec2.types.capacity_reservation_id_set.CapacityReservationIdSet"
    ]
    """<p>The IDs of the Capacity Reservations in which to launch the instances.</p>"""
    capacity_reservation_resource_group_arns: NotRequired[
        "capo_ec2.types.capacity_reservation_resource_group_arn_set.CapacityReservationResourceGroupArnSet"
    ]
    """<p>The ARNs of the Capacity Reservation Resource Groups in which to launch the instances.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: FleetCapacityReservationTargetRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "capacity_reservation_ids" in value:
        import capo_ec2.types.capacity_reservation_id_set

        capo_ec2.types.capacity_reservation_id_set._serialize_ec2_query(
            value["capacity_reservation_ids"],
            pairs,
            f"{key_prefix}CapacityReservationId",
        )
    if "capacity_reservation_resource_group_arns" in value:
        import capo_ec2.types.capacity_reservation_resource_group_arn_set

        capo_ec2.types.capacity_reservation_resource_group_arn_set._serialize_ec2_query(
            value["capacity_reservation_resource_group_arns"],
            pairs,
            f"{key_prefix}CapacityReservationResourceGroupArn",
        )
