"""Generated from Smithy shape ``com.amazonaws.ec2#RegisterTransitGatewayMulticastGroupMembersResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.transit_gateway_multicast_registered_group_members


class RegisterTransitGatewayMulticastGroupMembersResult(TypedDict, closed=True):
    registered_multicast_group_members: NotRequired[
        "capo_ec2.types.transit_gateway_multicast_registered_group_members.TransitGatewayMulticastRegisteredGroupMembers"
    ]
    """<p>Information about the registered transit gateway multicast group members.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> RegisterTransitGatewayMulticastGroupMembersResult:
    out: RegisterTransitGatewayMulticastGroupMembersResult = {}  # type: ignore[typeddict-item]
    child_registered_multicast_group_members = el.find(
        "registeredMulticastGroupMembers"
    )
    if child_registered_multicast_group_members is not None:
        import capo_ec2.types.transit_gateway_multicast_registered_group_members

        out["registered_multicast_group_members"] = (
            capo_ec2.types.transit_gateway_multicast_registered_group_members._deserialize_ec2_query(
                child_registered_multicast_group_members
            )
        )
    return out
