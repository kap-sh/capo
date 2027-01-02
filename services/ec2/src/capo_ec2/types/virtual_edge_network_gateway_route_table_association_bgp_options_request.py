"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkGatewayRouteTableAssociationBgpOptionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boxed_boolean
    import capo_ec2.types.virtual_edge_network_gateway_route_table_association_route_filter_request


class VirtualEdgeNetworkGatewayRouteTableAssociationBgpOptionsRequest(
    TypedDict, closed=True
):
    route_propagation_enabled: NotRequired["capo_ec2.types.boxed_boolean.BoxedBoolean"]
    """<p>Indicates whether to propagate routes that route server peers advertise to the forwarding information base (FIB). If <code>false</code>, route server peers can establish BGP sessions and their routes are added to the routing information base (RIB), but the routes are filtered out of the FIB. The default is <code>true</code>.</p>"""
    route_filter: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_route_table_association_route_filter_request.VirtualEdgeNetworkGatewayRouteTableAssociationRouteFilterRequest"
    ]
    """<p>The route filter for routes that route server peers advertise.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: VirtualEdgeNetworkGatewayRouteTableAssociationBgpOptionsRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "route_propagation_enabled" in value:
        pairs.append(
            (
                f"{key_prefix}RoutePropagationEnabled",
                "true" if value["route_propagation_enabled"] else "false",
            )
        )
    if "route_filter" in value:
        import capo_ec2.types.virtual_edge_network_gateway_route_table_association_route_filter_request

        capo_ec2.types.virtual_edge_network_gateway_route_table_association_route_filter_request._serialize_ec2_query(
            value["route_filter"], pairs, f"{key_prefix}RouteFilter"
        )
