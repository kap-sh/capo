"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkGatewayRouteList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.virtual_edge_network_gateway_route

VirtualEdgeNetworkGatewayRouteList: TypeAlias = list[
    "capo_ec2.types.virtual_edge_network_gateway_route.VirtualEdgeNetworkGatewayRoute"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> VirtualEdgeNetworkGatewayRouteList:
    import capo_ec2.types.virtual_edge_network_gateway_route

    out: VirtualEdgeNetworkGatewayRouteList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.virtual_edge_network_gateway_route._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> VirtualEdgeNetworkGatewayRouteList:
    import capo_ec2.types.virtual_edge_network_gateway_route

    out: VirtualEdgeNetworkGatewayRouteList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.virtual_edge_network_gateway_route._deserialize_ec2_query(
                child
            )
        )
    return out
