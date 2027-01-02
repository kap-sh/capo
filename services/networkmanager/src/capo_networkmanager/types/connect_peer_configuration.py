"""Generated from Smithy shape ``com.amazonaws.networkmanager#ConnectPeerConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.connect_peer_bgp_configuration_list
    import capo_networkmanager.types.constrained_string_list
    import capo_networkmanager.types.ip_address
    import capo_networkmanager.types.tunnel_protocol


class ConnectPeerConfiguration(TypedDict, closed=True):
    core_network_address: NotRequired["capo_networkmanager.types.ip_address.IPAddress"]
    """<p>The IP address of a core network.</p>"""
    peer_address: NotRequired["capo_networkmanager.types.ip_address.IPAddress"]
    """<p>The IP address of the Connect peer.</p>"""
    inside_cidr_blocks: NotRequired[
        "capo_networkmanager.types.constrained_string_list.ConstrainedStringList"
    ]
    """<p>The inside IP addresses used for a Connect peer configuration.</p>"""
    protocol: NotRequired["capo_networkmanager.types.tunnel_protocol.TunnelProtocol"]
    """<p>The protocol used for a Connect peer configuration.</p>"""
    bgp_configurations: NotRequired[
        "capo_networkmanager.types.connect_peer_bgp_configuration_list.ConnectPeerBgpConfigurationList"
    ]
    """<p>The Connect peer BGP configurations.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConnectPeerConfiguration:
    out: ConnectPeerConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("CoreNetworkAddress") is not None:
        out["core_network_address"] = data["CoreNetworkAddress"]
    if data.get("PeerAddress") is not None:
        out["peer_address"] = data["PeerAddress"]
    if data.get("InsideCidrBlocks") is not None:
        import capo_networkmanager.types.constrained_string_list

        out["inside_cidr_blocks"] = (
            capo_networkmanager.types.constrained_string_list._deserialize_json(
                data["InsideCidrBlocks"]
            )
        )
    if data.get("Protocol") is not None:
        import capo_networkmanager.types.tunnel_protocol

        out["protocol"] = capo_networkmanager.types.tunnel_protocol._deserialize_json(
            data["Protocol"]
        )
    if data.get("BgpConfigurations") is not None:
        import capo_networkmanager.types.connect_peer_bgp_configuration_list

        out["bgp_configurations"] = (
            capo_networkmanager.types.connect_peer_bgp_configuration_list._deserialize_json(
                data["BgpConfigurations"]
            )
        )
    return out
