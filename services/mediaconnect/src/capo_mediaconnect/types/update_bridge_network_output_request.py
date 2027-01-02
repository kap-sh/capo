"""Generated from Smithy shape ``com.amazonaws.mediaconnect#UpdateBridgeNetworkOutputRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.protocol


class UpdateBridgeNetworkOutputRequest(TypedDict, closed=True):
    ip_address: NotRequired["str"]
    """<p>The network output IP Address. </p>"""
    network_name: NotRequired["str"]
    """<p>The network output's gateway network name. </p>"""
    port: NotRequired["int"]
    """<p>The network output port. </p>"""
    protocol: NotRequired["capo_mediaconnect.types.protocol.Protocol"]
    """<p>The network output protocol. </p> <note> <p>Elemental MediaConnect no longer supports the Fujitsu QoS protocol. This reference is maintained for legacy purposes only.</p> </note>"""
    ttl: NotRequired["int"]
    """<p>The network output TTL. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateBridgeNetworkOutputRequest) -> dict:
    out: dict = {}
    if "ip_address" in value:
        out["ipAddress"] = value["ip_address"]
    if "network_name" in value:
        out["networkName"] = value["network_name"]
    if "port" in value:
        out["port"] = value["port"]
    if "protocol" in value:
        import capo_mediaconnect.types.protocol

        out["protocol"] = capo_mediaconnect.types.protocol._serialize_json(
            value["protocol"]
        )
    if "ttl" in value:
        out["ttl"] = value["ttl"]
    return out
