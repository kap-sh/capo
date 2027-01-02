"""Generated from Smithy shape ``com.amazonaws.ec2#DisassociateCapacityReservationBillingOwnerRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.account_id
    import capo_ec2.types.boolean
    import capo_ec2.types.capacity_reservation_id


class DisassociateCapacityReservationBillingOwnerRequest(TypedDict, closed=True):
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    capacity_reservation_id: NotRequired[
        "capo_ec2.types.capacity_reservation_id.CapacityReservationId"
    ]
    """<p>The ID of the Capacity Reservation.</p>"""
    unused_reservation_billing_owner_id: NotRequired[
        "capo_ec2.types.account_id.AccountID"
    ]
    """<p>The ID of the consumer account to which the request was sent.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DisassociateCapacityReservationBillingOwnerRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "capacity_reservation_id" in value:
        pairs.append(
            (
                f"{key_prefix}CapacityReservationId",
                str(value["capacity_reservation_id"]),
            )
        )
    if "unused_reservation_billing_owner_id" in value:
        pairs.append(
            (
                f"{key_prefix}UnusedReservationBillingOwnerId",
                str(value["unused_reservation_billing_owner_id"]),
            )
        )
