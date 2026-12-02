"""Generated from Smithy shape ``com.amazonaws.ec2#CreateVirtualEdgeNetworkGatewayAllowedAdvertisementResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.virtual_edge_network_gateway_allowed_advertisement


class CreateVirtualEdgeNetworkGatewayAllowedAdvertisementResult(TypedDict, closed=True):
    virtual_edge_network_gateway_allowed_advertisement: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_allowed_advertisement.VirtualEdgeNetworkGatewayAllowedAdvertisement"
    ]
    """<p>Information about the allowed advertisement.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: CreateVirtualEdgeNetworkGatewayAllowedAdvertisementResult,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "virtual_edge_network_gateway_allowed_advertisement" in value:
        import capo_ec2.types.virtual_edge_network_gateway_allowed_advertisement

        capo_ec2.types.virtual_edge_network_gateway_allowed_advertisement.serialize_ec2_query(
            value["virtual_edge_network_gateway_allowed_advertisement"],
            pairs,
            f"{key_prefix}VirtualEdgeNetworkGatewayAllowedAdvertisement",
        )


def deserialize_ec2_query(
    el: Element,
) -> CreateVirtualEdgeNetworkGatewayAllowedAdvertisementResult:
    out: CreateVirtualEdgeNetworkGatewayAllowedAdvertisementResult = {}  # type: ignore[typeddict-item]
    child_virtual_edge_network_gateway_allowed_advertisement = el.find(
        "virtualEdgeNetworkGatewayAllowedAdvertisement"
    )
    if child_virtual_edge_network_gateway_allowed_advertisement is not None:
        import capo_ec2.types.virtual_edge_network_gateway_allowed_advertisement

        out["virtual_edge_network_gateway_allowed_advertisement"] = (
            capo_ec2.types.virtual_edge_network_gateway_allowed_advertisement.deserialize_ec2_query(
                child_virtual_edge_network_gateway_allowed_advertisement
            )
        )
    return out
