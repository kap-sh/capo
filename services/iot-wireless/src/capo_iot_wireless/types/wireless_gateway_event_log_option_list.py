"""Generated from Smithy shape ``com.amazonaws.iotwireless#WirelessGatewayEventLogOptionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_wireless.types.wireless_gateway_event_log_option

WirelessGatewayEventLogOptionList: TypeAlias = list[
    "capo_iot_wireless.types.wireless_gateway_event_log_option.WirelessGatewayEventLogOption"
]


# --- restJson1 ser/de ---
def _serialize_json(value: WirelessGatewayEventLogOptionList) -> list:
    import capo_iot_wireless.types.wireless_gateway_event_log_option

    out: list = []
    for item in value:
        out.append(
            capo_iot_wireless.types.wireless_gateway_event_log_option._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> WirelessGatewayEventLogOptionList:
    import capo_iot_wireless.types.wireless_gateway_event_log_option

    out: WirelessGatewayEventLogOptionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iot_wireless.types.wireless_gateway_event_log_option._deserialize_json(
                item
            )
        )
    return out
