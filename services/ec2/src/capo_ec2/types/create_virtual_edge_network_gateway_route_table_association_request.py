"""Generated from Smithy shape ``com.amazonaws.ec2#CreateVirtualEdgeNetworkGatewayRouteTableAssociationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.secondary_subnet_id
    import capo_ec2.types.string
    import capo_ec2.types.tag_specification_list
    import capo_ec2.types.virtual_edge_network_gateway_route_table_association_bgp_options_request
    import capo_ec2.types.virtual_edge_network_gateway_route_table_id


class CreateVirtualEdgeNetworkGatewayRouteTableAssociationRequest(
    TypedDict, closed=True
):
    bgp_options: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_route_table_association_bgp_options_request.VirtualEdgeNetworkGatewayRouteTableAssociationBgpOptionsRequest"
    ]
    """<p>The BGP options for routes advertised by route server peers in the secondary subnet.</p>"""
    client_token: NotRequired["capo_ec2.types.string.String"]
    """<p>Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see <a href="https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html">Ensure Idempotency</a>.</p>"""
    virtual_edge_network_gateway_route_table_id: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_route_table_id.VirtualEdgeNetworkGatewayRouteTableId"
    ]
    """<p>The ID of the virtual edge network gateway route table.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    secondary_subnet_id: NotRequired[
        "capo_ec2.types.secondary_subnet_id.SecondarySubnetId"
    ]
    """<p>The ID of the secondary subnet.</p>"""
    tag_specifications: NotRequired[
        "capo_ec2.types.tag_specification_list.TagSpecificationList"
    ]
    """<p>The tags to assign to the virtual edge network gateway route table association.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: CreateVirtualEdgeNetworkGatewayRouteTableAssociationRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "bgp_options" in value:
        import capo_ec2.types.virtual_edge_network_gateway_route_table_association_bgp_options_request

        capo_ec2.types.virtual_edge_network_gateway_route_table_association_bgp_options_request._serialize_ec2_query(
            value["bgp_options"], pairs, f"{key_prefix}BgpOptions"
        )
    if "client_token" in value:
        pairs.append((f"{key_prefix}ClientToken", str(value["client_token"])))
    if "virtual_edge_network_gateway_route_table_id" in value:
        pairs.append(
            (
                f"{key_prefix}VirtualEdgeNetworkGatewayRouteTableId",
                str(value["virtual_edge_network_gateway_route_table_id"]),
            )
        )
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "secondary_subnet_id" in value:
        pairs.append(
            (f"{key_prefix}SecondarySubnetId", str(value["secondary_subnet_id"]))
        )
    if "tag_specifications" in value:
        import capo_ec2.types.tag_specification_list

        capo_ec2.types.tag_specification_list._serialize_ec2_query(
            value["tag_specifications"], pairs, f"{key_prefix}TagSpecification"
        )
