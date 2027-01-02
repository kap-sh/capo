"""Generated from Smithy shape ``com.amazonaws.ec2#ModifyInstanceCapacityReservationAttributesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.capacity_reservation_specification
    import capo_ec2.types.instance_id


class ModifyInstanceCapacityReservationAttributesRequest(TypedDict, closed=True):
    instance_id: NotRequired["capo_ec2.types.instance_id.InstanceId"]
    """<p>The ID of the instance to be modified.</p>"""
    capacity_reservation_specification: NotRequired[
        "capo_ec2.types.capacity_reservation_specification.CapacityReservationSpecification"
    ]
    """<p>Information about the Capacity Reservation targeting option.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ModifyInstanceCapacityReservationAttributesRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "instance_id" in value:
        pairs.append((f"{key_prefix}InstanceId", str(value["instance_id"])))
    if "capacity_reservation_specification" in value:
        import capo_ec2.types.capacity_reservation_specification

        capo_ec2.types.capacity_reservation_specification._serialize_ec2_query(
            value["capacity_reservation_specification"],
            pairs,
            f"{key_prefix}CapacityReservationSpecification",
        )
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
