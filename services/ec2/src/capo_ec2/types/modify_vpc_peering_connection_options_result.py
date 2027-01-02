"""Generated from Smithy shape ``com.amazonaws.ec2#ModifyVpcPeeringConnectionOptionsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.peering_connection_options


class ModifyVpcPeeringConnectionOptionsResult(TypedDict, closed=True):
    accepter_peering_connection_options: NotRequired[
        "capo_ec2.types.peering_connection_options.PeeringConnectionOptions"
    ]
    """<p>Information about the VPC peering connection options for the accepter VPC.</p>"""
    requester_peering_connection_options: NotRequired[
        "capo_ec2.types.peering_connection_options.PeeringConnectionOptions"
    ]
    """<p>Information about the VPC peering connection options for the requester VPC.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ModifyVpcPeeringConnectionOptionsResult:
    out: ModifyVpcPeeringConnectionOptionsResult = {}  # type: ignore[typeddict-item]
    child_accepter_peering_connection_options = el.find(
        "accepterPeeringConnectionOptions"
    )
    if child_accepter_peering_connection_options is not None:
        import capo_ec2.types.peering_connection_options

        out["accepter_peering_connection_options"] = (
            capo_ec2.types.peering_connection_options._deserialize_ec2_query(
                child_accepter_peering_connection_options
            )
        )
    child_requester_peering_connection_options = el.find(
        "requesterPeeringConnectionOptions"
    )
    if child_requester_peering_connection_options is not None:
        import capo_ec2.types.peering_connection_options

        out["requester_peering_connection_options"] = (
            capo_ec2.types.peering_connection_options._deserialize_ec2_query(
                child_requester_peering_connection_options
            )
        )
    return out
