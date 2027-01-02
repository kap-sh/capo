"""Generated from Smithy shape ``com.amazonaws.networkmanager#ConnectPeerBgpConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.ip_address
    import capo_networkmanager.types.long


class ConnectPeerBgpConfiguration(TypedDict, closed=True):
    core_network_asn: NotRequired["capo_networkmanager.types.long.Long"]
    """<p>The ASN of the Coret Network.</p>"""
    peer_asn: NotRequired["capo_networkmanager.types.long.Long"]
    """<p>The ASN of the Connect peer.</p>"""
    core_network_address: NotRequired["capo_networkmanager.types.ip_address.IPAddress"]
    """<p>The address of a core network.</p>"""
    peer_address: NotRequired["capo_networkmanager.types.ip_address.IPAddress"]
    """<p>The address of a core network Connect peer.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConnectPeerBgpConfiguration:
    out: ConnectPeerBgpConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("CoreNetworkAsn") is not None:
        out["core_network_asn"] = data["CoreNetworkAsn"]
    if data.get("PeerAsn") is not None:
        out["peer_asn"] = data["PeerAsn"]
    if data.get("CoreNetworkAddress") is not None:
        out["core_network_address"] = data["CoreNetworkAddress"]
    if data.get("PeerAddress") is not None:
        out["peer_address"] = data["PeerAddress"]
    return out
