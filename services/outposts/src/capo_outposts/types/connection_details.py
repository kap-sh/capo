"""Generated from Smithy shape ``com.amazonaws.outposts#ConnectionDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.cidr
    import capo_outposts.types.cidr_list
    import capo_outposts.types.server_endpoint
    import capo_outposts.types.wire_guard_public_key


class ConnectionDetails(TypedDict, closed=True):
    client_public_key: NotRequired[
        "capo_outposts.types.wire_guard_public_key.WireGuardPublicKey"
    ]
    """<p> The public key of the client. </p>"""
    server_public_key: NotRequired[
        "capo_outposts.types.wire_guard_public_key.WireGuardPublicKey"
    ]
    """<p> The public key of the server. </p>"""
    server_endpoint: NotRequired["capo_outposts.types.server_endpoint.ServerEndpoint"]
    """<p> The endpoint for the server. </p>"""
    client_tunnel_address: NotRequired["capo_outposts.types.cidr.CIDR"]
    """<p> The client tunnel address. </p>"""
    server_tunnel_address: NotRequired["capo_outposts.types.cidr.CIDR"]
    """<p> The server tunnel address. </p>"""
    allowed_ips: NotRequired["capo_outposts.types.cidr_list.CIDRList"]
    """<p> The allowed IP addresses. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConnectionDetails:
    out: ConnectionDetails = {}  # type: ignore[typeddict-item]
    if data.get("ClientPublicKey") is not None:
        out["client_public_key"] = data["ClientPublicKey"]
    if data.get("ServerPublicKey") is not None:
        out["server_public_key"] = data["ServerPublicKey"]
    if data.get("ServerEndpoint") is not None:
        out["server_endpoint"] = data["ServerEndpoint"]
    if data.get("ClientTunnelAddress") is not None:
        out["client_tunnel_address"] = data["ClientTunnelAddress"]
    if data.get("ServerTunnelAddress") is not None:
        out["server_tunnel_address"] = data["ServerTunnelAddress"]
    if data.get("AllowedIps") is not None:
        import capo_outposts.types.cidr_list

        out["allowed_ips"] = capo_outposts.types.cidr_list._deserialize_json(
            data["AllowedIps"]
        )
    return out
