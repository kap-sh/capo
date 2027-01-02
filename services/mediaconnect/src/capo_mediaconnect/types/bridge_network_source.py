"""Generated from Smithy shape ``com.amazonaws.mediaconnect#BridgeNetworkSource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.multicast_source_settings
    import capo_mediaconnect.types.protocol


class BridgeNetworkSource(TypedDict, closed=True):
    multicast_ip: NotRequired["str"]
    """<p> The network source multicast IP.</p>"""
    multicast_source_settings: NotRequired[
        "capo_mediaconnect.types.multicast_source_settings.MulticastSourceSettings"
    ]
    """<p>The settings related to the multicast source. </p>"""
    name: NotRequired["str"]
    """<p> The name of the network source.</p>"""
    network_name: NotRequired["str"]
    """<p> The network source's gateway network name.</p>"""
    port: NotRequired["int"]
    """<p> The network source port.</p>"""
    protocol: NotRequired["capo_mediaconnect.types.protocol.Protocol"]
    """<p> The network source protocol.</p> <note> <p>Elemental MediaConnect no longer supports the Fujitsu QoS protocol. This reference is maintained for legacy purposes only.</p> </note>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BridgeNetworkSource:
    out: BridgeNetworkSource = {}  # type: ignore[typeddict-item]
    if data.get("multicastIp") is not None:
        out["multicast_ip"] = data["multicastIp"]
    if data.get("multicastSourceSettings") is not None:
        import capo_mediaconnect.types.multicast_source_settings

        out["multicast_source_settings"] = (
            capo_mediaconnect.types.multicast_source_settings._deserialize_json(
                data["multicastSourceSettings"]
            )
        )
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("networkName") is not None:
        out["network_name"] = data["networkName"]
    if data.get("port") is not None:
        out["port"] = data["port"]
    if data.get("protocol") is not None:
        import capo_mediaconnect.types.protocol

        out["protocol"] = capo_mediaconnect.types.protocol._deserialize_json(
            data["protocol"]
        )
    return out
