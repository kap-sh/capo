"""Generated from Smithy shape ``com.amazonaws.ec2#TransitGatewayRouteList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.transit_gateway_route

TransitGatewayRouteList: TypeAlias = list[
    "capo_ec2.types.transit_gateway_route.TransitGatewayRoute"
]


# --- ec2Query ser/de ---
def deserialize_ec2_query(el: Element) -> TransitGatewayRouteList:
    import capo_ec2.types.transit_gateway_route

    out: TransitGatewayRouteList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.transit_gateway_route.deserialize_ec2_query(child))
    return out


def deserialize_ec2_query_flat(parent: Element, tag: str) -> TransitGatewayRouteList:
    import capo_ec2.types.transit_gateway_route

    out: TransitGatewayRouteList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.transit_gateway_route.deserialize_ec2_query(child))
    return out
