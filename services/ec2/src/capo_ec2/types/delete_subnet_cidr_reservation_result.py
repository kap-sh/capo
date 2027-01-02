"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteSubnetCidrReservationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.subnet_cidr_reservation


class DeleteSubnetCidrReservationResult(TypedDict, closed=True):
    deleted_subnet_cidr_reservation: NotRequired[
        "capo_ec2.types.subnet_cidr_reservation.SubnetCidrReservation"
    ]
    """<p>Information about the deleted subnet CIDR reservation.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DeleteSubnetCidrReservationResult:
    out: DeleteSubnetCidrReservationResult = {}  # type: ignore[typeddict-item]
    child_deleted_subnet_cidr_reservation = el.find("deletedSubnetCidrReservation")
    if child_deleted_subnet_cidr_reservation is not None:
        import capo_ec2.types.subnet_cidr_reservation

        out["deleted_subnet_cidr_reservation"] = (
            capo_ec2.types.subnet_cidr_reservation._deserialize_ec2_query(
                child_deleted_subnet_cidr_reservation
            )
        )
    return out
