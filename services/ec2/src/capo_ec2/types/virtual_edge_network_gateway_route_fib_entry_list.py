"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkGatewayRouteFibEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.virtual_edge_network_gateway_route_fib_entry

VirtualEdgeNetworkGatewayRouteFibEntryList: TypeAlias = list[
    "capo_ec2.types.virtual_edge_network_gateway_route_fib_entry.VirtualEdgeNetworkGatewayRouteFibEntry"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> VirtualEdgeNetworkGatewayRouteFibEntryList:
    import capo_ec2.types.virtual_edge_network_gateway_route_fib_entry

    out: VirtualEdgeNetworkGatewayRouteFibEntryList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.virtual_edge_network_gateway_route_fib_entry._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> VirtualEdgeNetworkGatewayRouteFibEntryList:
    import capo_ec2.types.virtual_edge_network_gateway_route_fib_entry

    out: VirtualEdgeNetworkGatewayRouteFibEntryList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.virtual_edge_network_gateway_route_fib_entry._deserialize_ec2_query(
                child
            )
        )
    return out
