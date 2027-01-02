"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeVirtualEdgeNetworkGatewayRouteTableAssociationsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.virtual_edge_network_gateway_route_table_association_list


class DescribeVirtualEdgeNetworkGatewayRouteTableAssociationsResult(
    TypedDict, closed=True
):
    virtual_edge_network_gateway_route_table_associations: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_route_table_association_list.VirtualEdgeNetworkGatewayRouteTableAssociationList"
    ]
    """<p>Information about the virtual edge network gateway route table associations.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> DescribeVirtualEdgeNetworkGatewayRouteTableAssociationsResult:
    out: DescribeVirtualEdgeNetworkGatewayRouteTableAssociationsResult = {}  # type: ignore[typeddict-item]
    child_virtual_edge_network_gateway_route_table_associations = el.find(
        "virtualEdgeNetworkGatewayRouteTableAssociationSet"
    )
    if child_virtual_edge_network_gateway_route_table_associations is not None:
        import capo_ec2.types.virtual_edge_network_gateway_route_table_association_list

        out["virtual_edge_network_gateway_route_table_associations"] = (
            capo_ec2.types.virtual_edge_network_gateway_route_table_association_list._deserialize_ec2_query(
                child_virtual_edge_network_gateway_route_table_associations
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
