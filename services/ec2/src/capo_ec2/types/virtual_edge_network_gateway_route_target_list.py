"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkGatewayRouteTargetList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.virtual_edge_network_gateway_route_target

VirtualEdgeNetworkGatewayRouteTargetList: TypeAlias = list[
    "capo_ec2.types.virtual_edge_network_gateway_route_target.VirtualEdgeNetworkGatewayRouteTarget"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> VirtualEdgeNetworkGatewayRouteTargetList:
    import capo_ec2.types.virtual_edge_network_gateway_route_target

    out: VirtualEdgeNetworkGatewayRouteTargetList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.virtual_edge_network_gateway_route_target._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> VirtualEdgeNetworkGatewayRouteTargetList:
    import capo_ec2.types.virtual_edge_network_gateway_route_target

    out: VirtualEdgeNetworkGatewayRouteTargetList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.virtual_edge_network_gateway_route_target._deserialize_ec2_query(
                child
            )
        )
    return out
