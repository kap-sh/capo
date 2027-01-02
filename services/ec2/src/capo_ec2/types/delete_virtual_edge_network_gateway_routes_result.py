"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteVirtualEdgeNetworkGatewayRoutesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.virtual_edge_network_gateway_route_list


class DeleteVirtualEdgeNetworkGatewayRoutesResult(TypedDict, closed=True):
    virtual_edge_network_gateway_routes: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_route_list.VirtualEdgeNetworkGatewayRouteList"
    ]
    """<p>Information about the routes that were deleted.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DeleteVirtualEdgeNetworkGatewayRoutesResult:
    out: DeleteVirtualEdgeNetworkGatewayRoutesResult = {}  # type: ignore[typeddict-item]
    child_virtual_edge_network_gateway_routes = el.find(
        "virtualEdgeNetworkGatewayRouteSet"
    )
    if child_virtual_edge_network_gateway_routes is not None:
        import capo_ec2.types.virtual_edge_network_gateway_route_list

        out["virtual_edge_network_gateway_routes"] = (
            capo_ec2.types.virtual_edge_network_gateway_route_list._deserialize_ec2_query(
                child_virtual_edge_network_gateway_routes
            )
        )
    return out
