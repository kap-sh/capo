"""Generated from Smithy shape ``com.amazonaws.location#WiFiAccessPoint``."""

from typing_extensions import TypedDict


class WiFiAccessPoint(TypedDict, closed=True):
    mac_address: "str"
    """<p>Medium access control address (Mac).</p>"""
    rss: "int"
    """<p>Received signal strength (dBm) of the WLAN measurement data.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: WiFiAccessPoint) -> dict:
    out: dict = {}
    out["MacAddress"] = value["mac_address"]
    out["Rss"] = value["rss"]
    return out
