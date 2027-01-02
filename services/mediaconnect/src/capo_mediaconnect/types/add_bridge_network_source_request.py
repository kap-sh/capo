"""Generated from Smithy shape ``com.amazonaws.mediaconnect#AddBridgeNetworkSourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.multicast_source_settings
    import capo_mediaconnect.types.protocol


class AddBridgeNetworkSourceRequest(TypedDict, closed=True):
    multicast_ip: NotRequired["str"]
    """<p> The network source multicast IP.</p>"""
    multicast_source_settings: NotRequired[
        "capo_mediaconnect.types.multicast_source_settings.MulticastSourceSettings"
    ]
    """<p> The settings related to the multicast source. </p>"""
    name: NotRequired["str"]
    """<p> The name of the network source. This name is used to reference the source and must be unique among sources in this bridge.</p>"""
    network_name: NotRequired["str"]
    """<p> The network source's gateway network name.</p>"""
    port: NotRequired["int"]
    """<p> The network source port.</p>"""
    protocol: NotRequired["capo_mediaconnect.types.protocol.Protocol"]
    """<p> The network source protocol.</p> <note> <p>Elemental MediaConnect no longer supports the Fujitsu QoS protocol. This reference is maintained for legacy purposes only.</p> </note>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AddBridgeNetworkSourceRequest) -> dict:
    out: dict = {}
    if "multicast_ip" in value:
        out["multicastIp"] = value["multicast_ip"]
    if "multicast_source_settings" in value:
        import capo_mediaconnect.types.multicast_source_settings

        out["multicastSourceSettings"] = (
            capo_mediaconnect.types.multicast_source_settings._serialize_json(
                value["multicast_source_settings"]
            )
        )
    if "name" in value:
        out["name"] = value["name"]
    if "network_name" in value:
        out["networkName"] = value["network_name"]
    if "port" in value:
        out["port"] = value["port"]
    if "protocol" in value:
        import capo_mediaconnect.types.protocol

        out["protocol"] = capo_mediaconnect.types.protocol._serialize_json(
            value["protocol"]
        )
    return out
