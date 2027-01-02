"""Generated from Smithy shape ``com.amazonaws.iotwireless#WirelessGatewayTaskDefinitionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_wireless.types.update_wireless_gateway_task_entry

WirelessGatewayTaskDefinitionList: TypeAlias = list[
    "capo_iot_wireless.types.update_wireless_gateway_task_entry.UpdateWirelessGatewayTaskEntry"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> WirelessGatewayTaskDefinitionList:
    import capo_iot_wireless.types.update_wireless_gateway_task_entry

    out: WirelessGatewayTaskDefinitionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iot_wireless.types.update_wireless_gateway_task_entry._deserialize_json(
                item
            )
        )
    return out
