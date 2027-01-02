"""Generated from Smithy shape ``com.amazonaws.iotwireless#StartSingleWirelessDeviceImportTaskRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.client_request_token
    import capo_iot_wireless.types.destination_name
    import capo_iot_wireless.types.device_name
    import capo_iot_wireless.types.positioning_config_status
    import capo_iot_wireless.types.sidewalk_single_start_import_info
    import capo_iot_wireless.types.tag_list


class StartSingleWirelessDeviceImportTaskRequest(TypedDict, closed=True):
    destination_name: "capo_iot_wireless.types.destination_name.DestinationName"
    """<p>The name of the Sidewalk destination that describes the IoT rule to route messages from the device in the import task that will be onboarded to AWS IoT Wireless.</p>"""
    client_request_token: NotRequired[
        "capo_iot_wireless.types.client_request_token.ClientRequestToken"
    ]
    device_name: NotRequired["capo_iot_wireless.types.device_name.DeviceName"]
    """<p>The name of the wireless device for which an import task is being started.</p>"""
    tags: NotRequired["capo_iot_wireless.types.tag_list.TagList"]
    positioning: NotRequired[
        "capo_iot_wireless.types.positioning_config_status.PositioningConfigStatus"
    ]
    """<p>The integration status of the Device Location feature for Sidewalk devices.</p>"""
    sidewalk: "capo_iot_wireless.types.sidewalk_single_start_import_info.SidewalkSingleStartImportInfo"
    """<p>The Sidewalk-related parameters for importing a single wireless device.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StartSingleWirelessDeviceImportTaskRequest) -> dict:
    out: dict = {}
    out["DestinationName"] = value["destination_name"]
    if "client_request_token" in value:
        out["ClientRequestToken"] = value["client_request_token"]
    if "device_name" in value:
        out["DeviceName"] = value["device_name"]
    if "tags" in value:
        import capo_iot_wireless.types.tag_list

        out["Tags"] = capo_iot_wireless.types.tag_list._serialize_json(value["tags"])
    if "positioning" in value:
        import capo_iot_wireless.types.positioning_config_status

        out["Positioning"] = (
            capo_iot_wireless.types.positioning_config_status._serialize_json(
                value["positioning"]
            )
        )
    import capo_iot_wireless.types.sidewalk_single_start_import_info

    out["Sidewalk"] = (
        capo_iot_wireless.types.sidewalk_single_start_import_info._serialize_json(
            value["sidewalk"]
        )
    )
    return out
