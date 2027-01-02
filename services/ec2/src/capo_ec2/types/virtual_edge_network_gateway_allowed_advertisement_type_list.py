"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkGatewayAllowedAdvertisementTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.virtual_edge_network_gateway_allowed_advertisement_type

VirtualEdgeNetworkGatewayAllowedAdvertisementTypeList: TypeAlias = list[
    "capo_ec2.types.virtual_edge_network_gateway_allowed_advertisement_type.VirtualEdgeNetworkGatewayAllowedAdvertisementType"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: VirtualEdgeNetworkGatewayAllowedAdvertisementTypeList,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.virtual_edge_network_gateway_allowed_advertisement_type

        capo_ec2.types.virtual_edge_network_gateway_allowed_advertisement_type._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )


def _deserialize_ec2_query(
    el: Element,
) -> VirtualEdgeNetworkGatewayAllowedAdvertisementTypeList:
    import capo_ec2.types.virtual_edge_network_gateway_allowed_advertisement_type

    out: VirtualEdgeNetworkGatewayAllowedAdvertisementTypeList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.virtual_edge_network_gateway_allowed_advertisement_type._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> VirtualEdgeNetworkGatewayAllowedAdvertisementTypeList:
    import capo_ec2.types.virtual_edge_network_gateway_allowed_advertisement_type

    out: VirtualEdgeNetworkGatewayAllowedAdvertisementTypeList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.virtual_edge_network_gateway_allowed_advertisement_type._deserialize_ec2_query(
                child
            )
        )
    return out
