"""Generated from Smithy shape ``com.amazonaws.ec2#TransitGatewayMulticastDomainList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.transit_gateway_multicast_domain

TransitGatewayMulticastDomainList: TypeAlias = list[
    "capo_ec2.types.transit_gateway_multicast_domain.TransitGatewayMulticastDomain"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> TransitGatewayMulticastDomainList:
    import capo_ec2.types.transit_gateway_multicast_domain

    out: TransitGatewayMulticastDomainList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.transit_gateway_multicast_domain._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> TransitGatewayMulticastDomainList:
    import capo_ec2.types.transit_gateway_multicast_domain

    out: TransitGatewayMulticastDomainList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.transit_gateway_multicast_domain._deserialize_ec2_query(
                child
            )
        )
    return out
