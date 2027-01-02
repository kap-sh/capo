"""Generated from Smithy shape ``com.amazonaws.iotwireless#GetLogLevelsByResourceTypesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.fuota_task_log_option_list
    import capo_iot_wireless.types.log_level
    import capo_iot_wireless.types.wireless_device_log_option_list
    import capo_iot_wireless.types.wireless_gateway_log_option_list


class GetLogLevelsByResourceTypesResponse(TypedDict, closed=True):
    default_log_level: NotRequired["capo_iot_wireless.types.log_level.LogLevel"]
    wireless_gateway_log_options: NotRequired[
        "capo_iot_wireless.types.wireless_gateway_log_option_list.WirelessGatewayLogOptionList"
    ]
    wireless_device_log_options: NotRequired[
        "capo_iot_wireless.types.wireless_device_log_option_list.WirelessDeviceLogOptionList"
    ]
    fuota_task_log_options: NotRequired[
        "capo_iot_wireless.types.fuota_task_log_option_list.FuotaTaskLogOptionList"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetLogLevelsByResourceTypesResponse:
    out: GetLogLevelsByResourceTypesResponse = {}  # type: ignore[typeddict-item]
    if data.get("DefaultLogLevel") is not None:
        import capo_iot_wireless.types.log_level

        out["default_log_level"] = capo_iot_wireless.types.log_level._deserialize_json(
            data["DefaultLogLevel"]
        )
    if data.get("WirelessGatewayLogOptions") is not None:
        import capo_iot_wireless.types.wireless_gateway_log_option_list

        out["wireless_gateway_log_options"] = (
            capo_iot_wireless.types.wireless_gateway_log_option_list._deserialize_json(
                data["WirelessGatewayLogOptions"]
            )
        )
    if data.get("WirelessDeviceLogOptions") is not None:
        import capo_iot_wireless.types.wireless_device_log_option_list

        out["wireless_device_log_options"] = (
            capo_iot_wireless.types.wireless_device_log_option_list._deserialize_json(
                data["WirelessDeviceLogOptions"]
            )
        )
    if data.get("FuotaTaskLogOptions") is not None:
        import capo_iot_wireless.types.fuota_task_log_option_list

        out["fuota_task_log_options"] = (
            capo_iot_wireless.types.fuota_task_log_option_list._deserialize_json(
                data["FuotaTaskLogOptions"]
            )
        )
    return out
