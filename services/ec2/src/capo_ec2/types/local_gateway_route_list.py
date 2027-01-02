"""Generated from Smithy shape ``com.amazonaws.ec2#LocalGatewayRouteList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.local_gateway_route

LocalGatewayRouteList: TypeAlias = list[
    "capo_ec2.types.local_gateway_route.LocalGatewayRoute"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> LocalGatewayRouteList:
    import capo_ec2.types.local_gateway_route

    out: LocalGatewayRouteList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.local_gateway_route._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> LocalGatewayRouteList:
    import capo_ec2.types.local_gateway_route

    out: LocalGatewayRouteList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.local_gateway_route._deserialize_ec2_query(child))
    return out
