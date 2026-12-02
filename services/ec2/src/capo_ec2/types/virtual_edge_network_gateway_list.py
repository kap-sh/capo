"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkGatewayList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.virtual_edge_network_gateway

VirtualEdgeNetworkGatewayList: TypeAlias = list[
    "capo_ec2.types.virtual_edge_network_gateway.VirtualEdgeNetworkGateway"
]


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: VirtualEdgeNetworkGatewayList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.virtual_edge_network_gateway

        capo_ec2.types.virtual_edge_network_gateway.serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )


def deserialize_ec2_query(el: Element) -> VirtualEdgeNetworkGatewayList:
    import capo_ec2.types.virtual_edge_network_gateway

    out: VirtualEdgeNetworkGatewayList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.virtual_edge_network_gateway.deserialize_ec2_query(child)
        )
    return out


def deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> VirtualEdgeNetworkGatewayList:
    import capo_ec2.types.virtual_edge_network_gateway

    out: VirtualEdgeNetworkGatewayList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.virtual_edge_network_gateway.deserialize_ec2_query(child)
        )
    return out
