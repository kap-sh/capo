"""Generated from Smithy shape ``com.amazonaws.iotwireless#WirelessGatewayLogOption``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.log_level
    import capo_iot_wireless.types.wireless_gateway_event_log_option_list
    import capo_iot_wireless.types.wireless_gateway_type


class WirelessGatewayLogOption(TypedDict, closed=True):
    type: "capo_iot_wireless.types.wireless_gateway_type.WirelessGatewayType"
    log_level: "capo_iot_wireless.types.log_level.LogLevel"
    events: NotRequired[
        "capo_iot_wireless.types.wireless_gateway_event_log_option_list.WirelessGatewayEventLogOptionList"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: WirelessGatewayLogOption) -> dict:
    out: dict = {}
    import capo_iot_wireless.types.wireless_gateway_type

    out["Type"] = capo_iot_wireless.types.wireless_gateway_type._serialize_json(
        value["type"]
    )
    import capo_iot_wireless.types.log_level

    out["LogLevel"] = capo_iot_wireless.types.log_level._serialize_json(
        value["log_level"]
    )
    if "events" in value:
        import capo_iot_wireless.types.wireless_gateway_event_log_option_list

        out["Events"] = (
            capo_iot_wireless.types.wireless_gateway_event_log_option_list._serialize_json(
                value["events"]
            )
        )
    return out


def _deserialize_json(data: dict) -> WirelessGatewayLogOption:
    out: WirelessGatewayLogOption = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_iot_wireless.types.wireless_gateway_type

        out["type"] = capo_iot_wireless.types.wireless_gateway_type._deserialize_json(
            data["Type"]
        )
    else:
        import typing

        out["type"] = typing.cast(
            "capo_iot_wireless.types.wireless_gateway_type.WirelessGatewayType", ""
        )
    if data.get("LogLevel") is not None:
        import capo_iot_wireless.types.log_level

        out["log_level"] = capo_iot_wireless.types.log_level._deserialize_json(
            data["LogLevel"]
        )
    else:
        import typing

        out["log_level"] = typing.cast("capo_iot_wireless.types.log_level.LogLevel", "")
    if data.get("Events") is not None:
        import capo_iot_wireless.types.wireless_gateway_event_log_option_list

        out["events"] = (
            capo_iot_wireless.types.wireless_gateway_event_log_option_list._deserialize_json(
                data["Events"]
            )
        )
    return out
