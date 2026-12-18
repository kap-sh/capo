"""Generated from Smithy shape ``com.amazonaws.iotwireless#GetWirelessDeviceStatisticsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.wireless_device_id


class GetWirelessDeviceStatisticsRequest(TypedDict, closed=True):
    wireless_device_id: "capo_iot_wireless.types.wireless_device_id.WirelessDeviceId"
    """<p>The ID of the wireless device for which to get the data.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetWirelessDeviceStatisticsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetWirelessDeviceStatisticsRequest:
    out: GetWirelessDeviceStatisticsRequest = {}  # type: ignore[typeddict-item]
    if data.get("WirelessDeviceId") is not None:
        out["wireless_device_id"] = data["WirelessDeviceId"]
    else:
        out["wireless_device_id"] = ""
    return out
