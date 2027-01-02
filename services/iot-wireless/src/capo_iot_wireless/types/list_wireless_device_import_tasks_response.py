"""Generated from Smithy shape ``com.amazonaws.iotwireless#ListWirelessDeviceImportTasksResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.next_token
    import capo_iot_wireless.types.wireless_device_import_task_list


class ListWirelessDeviceImportTasksResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_iot_wireless.types.next_token.NextToken"]
    """<p>The token to use to get the next set of results, or <code>null</code> if there are no additional results.</p>"""
    wireless_device_import_task_list: NotRequired[
        "capo_iot_wireless.types.wireless_device_import_task_list.WirelessDeviceImportTaskList"
    ]
    """<p>List of import tasks and summary information of onboarding status of devices in each import task.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListWirelessDeviceImportTasksResponse:
    out: ListWirelessDeviceImportTasksResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("WirelessDeviceImportTaskList") is not None:
        import capo_iot_wireless.types.wireless_device_import_task_list

        out["wireless_device_import_task_list"] = (
            capo_iot_wireless.types.wireless_device_import_task_list._deserialize_json(
                data["WirelessDeviceImportTaskList"]
            )
        )
    return out
