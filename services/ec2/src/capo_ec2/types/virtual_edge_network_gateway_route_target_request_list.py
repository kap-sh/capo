"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkGatewayRouteTargetRequestList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.virtual_edge_network_gateway_route_target_request

VirtualEdgeNetworkGatewayRouteTargetRequestList: TypeAlias = list[
    "capo_ec2.types.virtual_edge_network_gateway_route_target_request.VirtualEdgeNetworkGatewayRouteTargetRequest"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: VirtualEdgeNetworkGatewayRouteTargetRequestList,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.virtual_edge_network_gateway_route_target_request

        capo_ec2.types.virtual_edge_network_gateway_route_target_request._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
