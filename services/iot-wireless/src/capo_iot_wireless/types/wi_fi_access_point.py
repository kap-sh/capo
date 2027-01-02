"""Generated from Smithy shape ``com.amazonaws.iotwireless#WiFiAccessPoint``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.mac_address
    import capo_iot_wireless.types.rss


class WiFiAccessPoint(TypedDict, closed=True):
    mac_address: "capo_iot_wireless.types.mac_address.MacAddress"
    """<p>Wi-Fi MAC Address.</p>"""
    rss: "capo_iot_wireless.types.rss.RSS"
    """<p>Received signal strength (dBm) of the WLAN measurement data.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: WiFiAccessPoint) -> dict:
    out: dict = {}
    out["MacAddress"] = value["mac_address"]
    out["Rss"] = value["rss"]
    return out
