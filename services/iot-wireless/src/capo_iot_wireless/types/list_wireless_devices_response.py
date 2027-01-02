"""Generated from Smithy shape ``com.amazonaws.iotwireless#ListWirelessDevicesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.next_token
    import capo_iot_wireless.types.wireless_device_statistics_list


class ListWirelessDevicesResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_iot_wireless.types.next_token.NextToken"]
    """<p>The token to use to get the next set of results, or <b>null</b> if there are no additional results.</p>"""
    wireless_device_list: NotRequired[
        "capo_iot_wireless.types.wireless_device_statistics_list.WirelessDeviceStatisticsList"
    ]
    """<p>The ID of the wireless device.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListWirelessDevicesResponse:
    out: ListWirelessDevicesResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("WirelessDeviceList") is not None:
        import capo_iot_wireless.types.wireless_device_statistics_list

        out["wireless_device_list"] = (
            capo_iot_wireless.types.wireless_device_statistics_list._deserialize_json(
                data["WirelessDeviceList"]
            )
        )
    return out
