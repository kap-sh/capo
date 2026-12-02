"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteVirtualEdgeNetworkGatewayRouteTableAssociationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.string
    import capo_ec2.types.virtual_edge_network_gateway_route_table_association_id


class DeleteVirtualEdgeNetworkGatewayRouteTableAssociationRequest(
    TypedDict, closed=True
):
    client_token: NotRequired["capo_ec2.types.string.String"]
    """<p>Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see <a href="https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html">Ensure Idempotency</a>.</p>"""
    virtual_edge_network_gateway_route_table_association_id: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_route_table_association_id.VirtualEdgeNetworkGatewayRouteTableAssociationId"
    ]
    """<p>The ID of the virtual edge network gateway route table association.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: DeleteVirtualEdgeNetworkGatewayRouteTableAssociationRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "client_token" in value:
        pairs.append((f"{key_prefix}ClientToken", str(value["client_token"])))
    if "virtual_edge_network_gateway_route_table_association_id" in value:
        pairs.append(
            (
                f"{key_prefix}VirtualEdgeNetworkGatewayRouteTableAssociationId",
                str(value["virtual_edge_network_gateway_route_table_association_id"]),
            )
        )
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))


def deserialize_ec2_query(
    el: Element,
) -> DeleteVirtualEdgeNetworkGatewayRouteTableAssociationRequest:
    out: DeleteVirtualEdgeNetworkGatewayRouteTableAssociationRequest = {}  # type: ignore[typeddict-item]
    child_client_token = el.find("ClientToken")
    if child_client_token is not None:
        out["client_token"] = str(child_client_token.text or "")
    child_virtual_edge_network_gateway_route_table_association_id = el.find(
        "VirtualEdgeNetworkGatewayRouteTableAssociationId"
    )
    if child_virtual_edge_network_gateway_route_table_association_id is not None:
        out["virtual_edge_network_gateway_route_table_association_id"] = str(
            child_virtual_edge_network_gateway_route_table_association_id.text or ""
        )
    child_dry_run = el.find("DryRun")
    if child_dry_run is not None:
        out["dry_run"] = (child_dry_run.text or "").lower() == "true"
    return out
