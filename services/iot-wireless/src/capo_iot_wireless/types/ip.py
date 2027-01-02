"""Generated from Smithy shape ``com.amazonaws.iotwireless#Ip``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.ip_address


class Ip(TypedDict, closed=True):
    ip_address: "capo_iot_wireless.types.ip_address.IPAddress"
    """<p>IP address information.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Ip) -> dict:
    out: dict = {}
    out["IpAddress"] = value["ip_address"]
    return out
