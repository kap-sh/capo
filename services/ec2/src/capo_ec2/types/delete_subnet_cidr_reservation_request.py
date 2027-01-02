"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteSubnetCidrReservationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.subnet_cidr_reservation_id


class DeleteSubnetCidrReservationRequest(TypedDict, closed=True):
    subnet_cidr_reservation_id: NotRequired[
        "capo_ec2.types.subnet_cidr_reservation_id.SubnetCidrReservationId"
    ]
    """<p>The ID of the subnet CIDR reservation.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DeleteSubnetCidrReservationRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "subnet_cidr_reservation_id" in value:
        pairs.append(
            (
                f"{key_prefix}SubnetCidrReservationId",
                str(value["subnet_cidr_reservation_id"]),
            )
        )
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
