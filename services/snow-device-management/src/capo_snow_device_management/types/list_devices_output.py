"""Generated from Smithy shape ``com.amazonaws.snowdevicemanagement#ListDevicesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_snow_device_management.types.device_summary_list
    import capo_snow_device_management.types.next_token


class ListDevicesOutput(TypedDict, closed=True):
    devices: NotRequired[
        "capo_snow_device_management.types.device_summary_list.DeviceSummaryList"
    ]
    """<p>A list of device structures that contain information about the device.</p>"""
    next_token: NotRequired["capo_snow_device_management.types.next_token.NextToken"]
    """<p>A pagination token to continue to the next page of devices.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDevicesOutput:
    out: ListDevicesOutput = {}  # type: ignore[typeddict-item]
    if data.get("devices") is not None:
        import capo_snow_device_management.types.device_summary_list

        out["devices"] = (
            capo_snow_device_management.types.device_summary_list._deserialize_json(
                data["devices"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
