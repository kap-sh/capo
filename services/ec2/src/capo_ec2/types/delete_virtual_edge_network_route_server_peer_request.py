"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteVirtualEdgeNetworkRouteServerPeerRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.string
    import capo_ec2.types.virtual_edge_network_route_server_peer_id


class DeleteVirtualEdgeNetworkRouteServerPeerRequest(TypedDict, closed=True):
    client_token: NotRequired["capo_ec2.types.string.String"]
    """<p>Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see <a href="https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html">Ensure Idempotency</a>.</p>"""
    virtual_edge_network_route_server_peer_id: NotRequired[
        "capo_ec2.types.virtual_edge_network_route_server_peer_id.VirtualEdgeNetworkRouteServerPeerId"
    ]
    """<p>The ID of the route server peer.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DeleteVirtualEdgeNetworkRouteServerPeerRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "client_token" in value:
        pairs.append((f"{key_prefix}ClientToken", str(value["client_token"])))
    if "virtual_edge_network_route_server_peer_id" in value:
        pairs.append(
            (
                f"{key_prefix}VirtualEdgeNetworkRouteServerPeerId",
                str(value["virtual_edge_network_route_server_peer_id"]),
            )
        )
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
