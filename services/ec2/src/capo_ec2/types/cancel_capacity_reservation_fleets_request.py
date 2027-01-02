"""Generated from Smithy shape ``com.amazonaws.ec2#CancelCapacityReservationFleetsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.capacity_reservation_fleet_id_set


class CancelCapacityReservationFleetsRequest(TypedDict, closed=True):
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    capacity_reservation_fleet_ids: NotRequired[
        "capo_ec2.types.capacity_reservation_fleet_id_set.CapacityReservationFleetIdSet"
    ]
    """<p>The IDs of the Capacity Reservation Fleets to cancel.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: CancelCapacityReservationFleetsRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "capacity_reservation_fleet_ids" in value:
        import capo_ec2.types.capacity_reservation_fleet_id_set

        capo_ec2.types.capacity_reservation_fleet_id_set._serialize_ec2_query(
            value["capacity_reservation_fleet_ids"],
            pairs,
            f"{key_prefix}CapacityReservationFleetId",
        )
