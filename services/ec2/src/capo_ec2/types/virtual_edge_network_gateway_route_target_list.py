"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkGatewayRouteTargetList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.virtual_edge_network_gateway_route_target

VirtualEdgeNetworkGatewayRouteTargetList: TypeAlias = list[
    "capo_ec2.types.virtual_edge_network_gateway_route_target.VirtualEdgeNetworkGatewayRouteTarget"
]


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: VirtualEdgeNetworkGatewayRouteTargetList,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.virtual_edge_network_gateway_route_target

        capo_ec2.types.virtual_edge_network_gateway_route_target.serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )


def deserialize_ec2_query(el: Element) -> VirtualEdgeNetworkGatewayRouteTargetList:
    import capo_ec2.types.virtual_edge_network_gateway_route_target

    out: VirtualEdgeNetworkGatewayRouteTargetList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.virtual_edge_network_gateway_route_target.deserialize_ec2_query(
                child
            )
        )
    return out


def deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> VirtualEdgeNetworkGatewayRouteTargetList:
    import capo_ec2.types.virtual_edge_network_gateway_route_target

    out: VirtualEdgeNetworkGatewayRouteTargetList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.virtual_edge_network_gateway_route_target.deserialize_ec2_query(
                child
            )
        )
    return out
