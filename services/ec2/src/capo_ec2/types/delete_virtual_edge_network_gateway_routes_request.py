"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteVirtualEdgeNetworkGatewayRoutesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.virtual_edge_network_gateway_destination_cidr_block_list
    import capo_ec2.types.virtual_edge_network_gateway_route_table_id


class DeleteVirtualEdgeNetworkGatewayRoutesRequest(TypedDict, closed=True):
    virtual_edge_network_gateway_route_table_id: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_route_table_id.VirtualEdgeNetworkGatewayRouteTableId"
    ]
    """<p>The ID of the virtual edge network gateway route table.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    ipv4_destination_cidr_blocks: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_destination_cidr_block_list.VirtualEdgeNetworkGatewayDestinationCidrBlockList"
    ]
    """<p>The IPv4 destination CIDR blocks of the routes to delete. You must specify either <code>Ipv4DestinationCidrBlocks</code> or <code>Ipv6DestinationCidrBlocks</code>, but not both.</p>"""
    ipv6_destination_cidr_blocks: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_destination_cidr_block_list.VirtualEdgeNetworkGatewayDestinationCidrBlockList"
    ]
    """<p>The IPv6 destination CIDR blocks of the routes to delete. You must specify either <code>Ipv4DestinationCidrBlocks</code> or <code>Ipv6DestinationCidrBlocks</code>, but not both.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: DeleteVirtualEdgeNetworkGatewayRoutesRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "virtual_edge_network_gateway_route_table_id" in value:
        pairs.append(
            (
                f"{key_prefix}VirtualEdgeNetworkGatewayRouteTableId",
                str(value["virtual_edge_network_gateway_route_table_id"]),
            )
        )
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "ipv4_destination_cidr_blocks" in value:
        import capo_ec2.types.virtual_edge_network_gateway_destination_cidr_block_list

        capo_ec2.types.virtual_edge_network_gateway_destination_cidr_block_list.serialize_ec2_query(
            value["ipv4_destination_cidr_blocks"],
            pairs,
            f"{key_prefix}Ipv4DestinationCidrBlock",
        )
    if "ipv6_destination_cidr_blocks" in value:
        import capo_ec2.types.virtual_edge_network_gateway_destination_cidr_block_list

        capo_ec2.types.virtual_edge_network_gateway_destination_cidr_block_list.serialize_ec2_query(
            value["ipv6_destination_cidr_blocks"],
            pairs,
            f"{key_prefix}Ipv6DestinationCidrBlock",
        )


def deserialize_ec2_query(el: Element) -> DeleteVirtualEdgeNetworkGatewayRoutesRequest:
    out: DeleteVirtualEdgeNetworkGatewayRoutesRequest = {}  # type: ignore[typeddict-item]
    child_virtual_edge_network_gateway_route_table_id = el.find(
        "VirtualEdgeNetworkGatewayRouteTableId"
    )
    if child_virtual_edge_network_gateway_route_table_id is not None:
        out["virtual_edge_network_gateway_route_table_id"] = str(
            child_virtual_edge_network_gateway_route_table_id.text or ""
        )
    child_dry_run = el.find("DryRun")
    if child_dry_run is not None:
        out["dry_run"] = (child_dry_run.text or "").lower() == "true"
    child_ipv4_destination_cidr_blocks = el.find("Ipv4DestinationCidrBlock")
    if child_ipv4_destination_cidr_blocks is not None:
        import capo_ec2.types.virtual_edge_network_gateway_destination_cidr_block_list

        out["ipv4_destination_cidr_blocks"] = (
            capo_ec2.types.virtual_edge_network_gateway_destination_cidr_block_list.deserialize_ec2_query(
                child_ipv4_destination_cidr_blocks
            )
        )
    child_ipv6_destination_cidr_blocks = el.find("Ipv6DestinationCidrBlock")
    if child_ipv6_destination_cidr_blocks is not None:
        import capo_ec2.types.virtual_edge_network_gateway_destination_cidr_block_list

        out["ipv6_destination_cidr_blocks"] = (
            capo_ec2.types.virtual_edge_network_gateway_destination_cidr_block_list.deserialize_ec2_query(
                child_ipv6_destination_cidr_blocks
            )
        )
    return out
