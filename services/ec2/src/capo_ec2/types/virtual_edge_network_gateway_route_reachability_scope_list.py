"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkGatewayRouteReachabilityScopeList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.virtual_edge_network_gateway_route_reachability_scope

VirtualEdgeNetworkGatewayRouteReachabilityScopeList: TypeAlias = list[
    "capo_ec2.types.virtual_edge_network_gateway_route_reachability_scope.VirtualEdgeNetworkGatewayRouteReachabilityScope"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: VirtualEdgeNetworkGatewayRouteReachabilityScopeList,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.virtual_edge_network_gateway_route_reachability_scope

        capo_ec2.types.virtual_edge_network_gateway_route_reachability_scope._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )


def _deserialize_ec2_query(
    el: Element,
) -> VirtualEdgeNetworkGatewayRouteReachabilityScopeList:
    import capo_ec2.types.virtual_edge_network_gateway_route_reachability_scope

    out: VirtualEdgeNetworkGatewayRouteReachabilityScopeList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.virtual_edge_network_gateway_route_reachability_scope._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> VirtualEdgeNetworkGatewayRouteReachabilityScopeList:
    import capo_ec2.types.virtual_edge_network_gateway_route_reachability_scope

    out: VirtualEdgeNetworkGatewayRouteReachabilityScopeList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.virtual_edge_network_gateway_route_reachability_scope._deserialize_ec2_query(
                child
            )
        )
    return out
