"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkGatewayRouteTableList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.virtual_edge_network_gateway_route_table

VirtualEdgeNetworkGatewayRouteTableList: TypeAlias = list[
    "capo_ec2.types.virtual_edge_network_gateway_route_table.VirtualEdgeNetworkGatewayRouteTable"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> VirtualEdgeNetworkGatewayRouteTableList:
    import capo_ec2.types.virtual_edge_network_gateway_route_table

    out: VirtualEdgeNetworkGatewayRouteTableList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.virtual_edge_network_gateway_route_table._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> VirtualEdgeNetworkGatewayRouteTableList:
    import capo_ec2.types.virtual_edge_network_gateway_route_table

    out: VirtualEdgeNetworkGatewayRouteTableList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.virtual_edge_network_gateway_route_table._deserialize_ec2_query(
                child
            )
        )
    return out
