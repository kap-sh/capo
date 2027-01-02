"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkGatewayRouteRequestList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.virtual_edge_network_gateway_route_request

VirtualEdgeNetworkGatewayRouteRequestList: TypeAlias = list[
    "capo_ec2.types.virtual_edge_network_gateway_route_request.VirtualEdgeNetworkGatewayRouteRequest"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: VirtualEdgeNetworkGatewayRouteRequestList,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.virtual_edge_network_gateway_route_request

        capo_ec2.types.virtual_edge_network_gateway_route_request._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
