"""Generated from Smithy shape ``com.amazonaws.ec2#AcceptVpcPeeringConnectionResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.vpc_peering_connection


class AcceptVpcPeeringConnectionResult(TypedDict, closed=True):
    vpc_peering_connection: NotRequired[
        "capo_ec2.types.vpc_peering_connection.VpcPeeringConnection"
    ]
    """<p>Information about the VPC peering connection.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> AcceptVpcPeeringConnectionResult:
    out: AcceptVpcPeeringConnectionResult = {}  # type: ignore[typeddict-item]
    child_vpc_peering_connection = el.find("vpcPeeringConnection")
    if child_vpc_peering_connection is not None:
        import capo_ec2.types.vpc_peering_connection

        out["vpc_peering_connection"] = (
            capo_ec2.types.vpc_peering_connection._deserialize_ec2_query(
                child_vpc_peering_connection
            )
        )
    return out
