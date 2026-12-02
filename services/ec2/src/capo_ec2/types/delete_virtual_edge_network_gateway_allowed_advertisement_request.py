"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteVirtualEdgeNetworkGatewayAllowedAdvertisementRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.string
    import capo_ec2.types.virtual_edge_network_gateway_id


class DeleteVirtualEdgeNetworkGatewayAllowedAdvertisementRequest(
    TypedDict, closed=True
):
    virtual_edge_network_gateway_id: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_id.VirtualEdgeNetworkGatewayId"
    ]
    """<p>The ID of the virtual edge network gateway.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    ipv4_cidr_block: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv4 CIDR block of the allowed advertisement. You must specify either <code>Ipv4CidrBlock</code> or <code>Ipv6CidrBlock</code>, but not both.</p>"""
    ipv6_cidr_block: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv6 CIDR block of the allowed advertisement. You must specify either <code>Ipv4CidrBlock</code> or <code>Ipv6CidrBlock</code>, but not both.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: DeleteVirtualEdgeNetworkGatewayAllowedAdvertisementRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "virtual_edge_network_gateway_id" in value:
        pairs.append(
            (
                f"{key_prefix}VirtualEdgeNetworkGatewayId",
                str(value["virtual_edge_network_gateway_id"]),
            )
        )
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "ipv4_cidr_block" in value:
        pairs.append((f"{key_prefix}Ipv4CidrBlock", str(value["ipv4_cidr_block"])))
    if "ipv6_cidr_block" in value:
        pairs.append((f"{key_prefix}Ipv6CidrBlock", str(value["ipv6_cidr_block"])))


def deserialize_ec2_query(
    el: Element,
) -> DeleteVirtualEdgeNetworkGatewayAllowedAdvertisementRequest:
    out: DeleteVirtualEdgeNetworkGatewayAllowedAdvertisementRequest = {}  # type: ignore[typeddict-item]
    child_virtual_edge_network_gateway_id = el.find("VirtualEdgeNetworkGatewayId")
    if child_virtual_edge_network_gateway_id is not None:
        out["virtual_edge_network_gateway_id"] = str(
            child_virtual_edge_network_gateway_id.text or ""
        )
    child_dry_run = el.find("DryRun")
    if child_dry_run is not None:
        out["dry_run"] = (child_dry_run.text or "").lower() == "true"
    child_ipv4_cidr_block = el.find("Ipv4CidrBlock")
    if child_ipv4_cidr_block is not None:
        out["ipv4_cidr_block"] = str(child_ipv4_cidr_block.text or "")
    child_ipv6_cidr_block = el.find("Ipv6CidrBlock")
    if child_ipv6_cidr_block is not None:
        out["ipv6_cidr_block"] = str(child_ipv6_cidr_block.text or "")
    return out
