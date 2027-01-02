"""Generated from Smithy shape ``com.amazonaws.iotwireless#GetWirelessDeviceStatisticsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.wireless_device_id


class GetWirelessDeviceStatisticsRequest(TypedDict, closed=True):
    wireless_device_id: "capo_iot_wireless.types.wireless_device_id.WirelessDeviceId"
    """<p>The ID of the wireless device for which to get the data.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetWirelessDeviceStatisticsRequest) -> dict:
    out: dict = {}
    return out
