"""Generated from Smithy shape ``com.amazonaws.ec2#TransitGatewayMulticastGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.transit_gateway_multicast_group

TransitGatewayMulticastGroupList: TypeAlias = list[
    "capo_ec2.types.transit_gateway_multicast_group.TransitGatewayMulticastGroup"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> TransitGatewayMulticastGroupList:
    import capo_ec2.types.transit_gateway_multicast_group

    out: TransitGatewayMulticastGroupList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.transit_gateway_multicast_group._deserialize_ec2_query(child)
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> TransitGatewayMulticastGroupList:
    import capo_ec2.types.transit_gateway_multicast_group

    out: TransitGatewayMulticastGroupList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.transit_gateway_multicast_group._deserialize_ec2_query(child)
        )
    return out
