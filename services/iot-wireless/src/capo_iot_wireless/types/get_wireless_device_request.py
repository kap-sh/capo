"""Generated from Smithy shape ``com.amazonaws.iotwireless#GetWirelessDeviceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.identifier
    import capo_iot_wireless.types.wireless_device_id_type


class GetWirelessDeviceRequest(TypedDict, closed=True):
    identifier: "capo_iot_wireless.types.identifier.Identifier"
    """<p>The identifier of the wireless device to get.</p>"""
    identifier_type: (
        "capo_iot_wireless.types.wireless_device_id_type.WirelessDeviceIdType"
    )
    """<p>The type of identifier used in <code>identifier</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetWirelessDeviceRequest) -> dict:
    out: dict = {}
    return out
