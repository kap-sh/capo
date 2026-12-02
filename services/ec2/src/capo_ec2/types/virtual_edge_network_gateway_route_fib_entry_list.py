"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkGatewayRouteFibEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.virtual_edge_network_gateway_route_fib_entry

VirtualEdgeNetworkGatewayRouteFibEntryList: TypeAlias = list[
    "capo_ec2.types.virtual_edge_network_gateway_route_fib_entry.VirtualEdgeNetworkGatewayRouteFibEntry"
]


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: VirtualEdgeNetworkGatewayRouteFibEntryList,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.virtual_edge_network_gateway_route_fib_entry

        capo_ec2.types.virtual_edge_network_gateway_route_fib_entry.serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )


def deserialize_ec2_query(el: Element) -> VirtualEdgeNetworkGatewayRouteFibEntryList:
    import capo_ec2.types.virtual_edge_network_gateway_route_fib_entry

    out: VirtualEdgeNetworkGatewayRouteFibEntryList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.virtual_edge_network_gateway_route_fib_entry.deserialize_ec2_query(
                child
            )
        )
    return out


def deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> VirtualEdgeNetworkGatewayRouteFibEntryList:
    import capo_ec2.types.virtual_edge_network_gateway_route_fib_entry

    out: VirtualEdgeNetworkGatewayRouteFibEntryList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.virtual_edge_network_gateway_route_fib_entry.deserialize_ec2_query(
                child
            )
        )
    return out
