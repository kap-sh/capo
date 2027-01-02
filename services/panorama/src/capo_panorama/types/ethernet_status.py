"""Generated from Smithy shape ``com.amazonaws.panorama#EthernetStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_panorama.types.hw_address
    import capo_panorama.types.ip_address
    import capo_panorama.types.network_connection_status


class EthernetStatus(TypedDict, closed=True):
    ip_address: NotRequired["capo_panorama.types.ip_address.IpAddress"]
    """<p>The device's IP address.</p>"""
    connection_status: NotRequired[
        "capo_panorama.types.network_connection_status.NetworkConnectionStatus"
    ]
    """<p>The device's connection status.</p>"""
    hw_address: NotRequired["capo_panorama.types.hw_address.HwAddress"]
    """<p>The device's physical address.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EthernetStatus:
    out: EthernetStatus = {}  # type: ignore[typeddict-item]
    if data.get("IpAddress") is not None:
        out["ip_address"] = data["IpAddress"]
    if data.get("ConnectionStatus") is not None:
        out["connection_status"] = data["ConnectionStatus"]
    if data.get("HwAddress") is not None:
        out["hw_address"] = data["HwAddress"]
    return out
