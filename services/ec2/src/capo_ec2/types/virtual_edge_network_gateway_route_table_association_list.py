"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkGatewayRouteTableAssociationList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.virtual_edge_network_gateway_route_table_association

VirtualEdgeNetworkGatewayRouteTableAssociationList: TypeAlias = list[
    "capo_ec2.types.virtual_edge_network_gateway_route_table_association.VirtualEdgeNetworkGatewayRouteTableAssociation"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> VirtualEdgeNetworkGatewayRouteTableAssociationList:
    import capo_ec2.types.virtual_edge_network_gateway_route_table_association

    out: VirtualEdgeNetworkGatewayRouteTableAssociationList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.virtual_edge_network_gateway_route_table_association._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> VirtualEdgeNetworkGatewayRouteTableAssociationList:
    import capo_ec2.types.virtual_edge_network_gateway_route_table_association

    out: VirtualEdgeNetworkGatewayRouteTableAssociationList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.virtual_edge_network_gateway_route_table_association._deserialize_ec2_query(
                child
            )
        )
    return out
