"""Generated from Smithy shape ``com.amazonaws.ec2#PurchaseCapacityBlockExtensionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.capacity_reservation_id
    import capo_ec2.types.offering_id


class PurchaseCapacityBlockExtensionRequest(TypedDict, closed=True):
    capacity_block_extension_offering_id: NotRequired[
        "capo_ec2.types.offering_id.OfferingId"
    ]
    """<p>The ID of the Capacity Block extension offering to purchase.</p>"""
    capacity_reservation_id: NotRequired[
        "capo_ec2.types.capacity_reservation_id.CapacityReservationId"
    ]
    """<p>The ID of the Capacity reservation to be extended.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: PurchaseCapacityBlockExtensionRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "capacity_block_extension_offering_id" in value:
        pairs.append(
            (
                f"{key_prefix}CapacityBlockExtensionOfferingId",
                str(value["capacity_block_extension_offering_id"]),
            )
        )
    if "capacity_reservation_id" in value:
        pairs.append(
            (
                f"{key_prefix}CapacityReservationId",
                str(value["capacity_reservation_id"]),
            )
        )
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
