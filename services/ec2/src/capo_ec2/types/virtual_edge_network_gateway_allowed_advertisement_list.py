"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkGatewayAllowedAdvertisementList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.virtual_edge_network_gateway_allowed_advertisement

VirtualEdgeNetworkGatewayAllowedAdvertisementList: TypeAlias = list[
    "capo_ec2.types.virtual_edge_network_gateway_allowed_advertisement.VirtualEdgeNetworkGatewayAllowedAdvertisement"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> VirtualEdgeNetworkGatewayAllowedAdvertisementList:
    import capo_ec2.types.virtual_edge_network_gateway_allowed_advertisement

    out: VirtualEdgeNetworkGatewayAllowedAdvertisementList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.virtual_edge_network_gateway_allowed_advertisement._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> VirtualEdgeNetworkGatewayAllowedAdvertisementList:
    import capo_ec2.types.virtual_edge_network_gateway_allowed_advertisement

    out: VirtualEdgeNetworkGatewayAllowedAdvertisementList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.virtual_edge_network_gateway_allowed_advertisement._deserialize_ec2_query(
                child
            )
        )
    return out
