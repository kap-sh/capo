"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeVirtualEdgeNetworkGatewayAllowedAdvertisementsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.virtual_edge_network_gateway_allowed_advertisement_list


class DescribeVirtualEdgeNetworkGatewayAllowedAdvertisementsResult(
    TypedDict, closed=True
):
    virtual_edge_network_gateway_allowed_advertisements: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_allowed_advertisement_list.VirtualEdgeNetworkGatewayAllowedAdvertisementList"
    ]
    """<p>Information about the allowed advertisements.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: DescribeVirtualEdgeNetworkGatewayAllowedAdvertisementsResult,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "virtual_edge_network_gateway_allowed_advertisements" in value:
        import capo_ec2.types.virtual_edge_network_gateway_allowed_advertisement_list

        capo_ec2.types.virtual_edge_network_gateway_allowed_advertisement_list.serialize_ec2_query(
            value["virtual_edge_network_gateway_allowed_advertisements"],
            pairs,
            f"{key_prefix}VirtualEdgeNetworkGatewayAllowedAdvertisementSet",
        )
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))


def deserialize_ec2_query(
    el: Element,
) -> DescribeVirtualEdgeNetworkGatewayAllowedAdvertisementsResult:
    out: DescribeVirtualEdgeNetworkGatewayAllowedAdvertisementsResult = {}  # type: ignore[typeddict-item]
    child_virtual_edge_network_gateway_allowed_advertisements = el.find(
        "virtualEdgeNetworkGatewayAllowedAdvertisementSet"
    )
    if child_virtual_edge_network_gateway_allowed_advertisements is not None:
        import capo_ec2.types.virtual_edge_network_gateway_allowed_advertisement_list

        out["virtual_edge_network_gateway_allowed_advertisements"] = (
            capo_ec2.types.virtual_edge_network_gateway_allowed_advertisement_list.deserialize_ec2_query(
                child_virtual_edge_network_gateway_allowed_advertisements
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
