"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkGatewayRouteRibEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.virtual_edge_network_gateway_route_rib_entry

VirtualEdgeNetworkGatewayRouteRibEntryList: TypeAlias = list[
    "capo_ec2.types.virtual_edge_network_gateway_route_rib_entry.VirtualEdgeNetworkGatewayRouteRibEntry"
]


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: VirtualEdgeNetworkGatewayRouteRibEntryList,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.virtual_edge_network_gateway_route_rib_entry

        capo_ec2.types.virtual_edge_network_gateway_route_rib_entry.serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )


def deserialize_ec2_query(el: Element) -> VirtualEdgeNetworkGatewayRouteRibEntryList:
    import capo_ec2.types.virtual_edge_network_gateway_route_rib_entry

    out: VirtualEdgeNetworkGatewayRouteRibEntryList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.virtual_edge_network_gateway_route_rib_entry.deserialize_ec2_query(
                child
            )
        )
    return out


def deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> VirtualEdgeNetworkGatewayRouteRibEntryList:
    import capo_ec2.types.virtual_edge_network_gateway_route_rib_entry

    out: VirtualEdgeNetworkGatewayRouteRibEntryList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.virtual_edge_network_gateway_route_rib_entry.deserialize_ec2_query(
                child
            )
        )
    return out
