"""Generated from Smithy shape ``com.amazonaws.iotwireless#UpdateWirelessGatewayTaskEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.lo_ra_wan_update_gateway_task_entry
    import capo_iot_wireless.types.wireless_gateway_task_definition_arn
    import capo_iot_wireless.types.wireless_gateway_task_definition_id


class UpdateWirelessGatewayTaskEntry(TypedDict, closed=True):
    id: NotRequired[
        "capo_iot_wireless.types.wireless_gateway_task_definition_id.WirelessGatewayTaskDefinitionId"
    ]
    """<p>The ID of the new wireless gateway task entry.</p>"""
    lo_ra_wan: NotRequired[
        "capo_iot_wireless.types.lo_ra_wan_update_gateway_task_entry.LoRaWANUpdateGatewayTaskEntry"
    ]
    """<p>The properties that relate to the LoRaWAN wireless gateway.</p>"""
    arn: NotRequired[
        "capo_iot_wireless.types.wireless_gateway_task_definition_arn.WirelessGatewayTaskDefinitionArn"
    ]
    """<p>The Amazon Resource Name of the resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateWirelessGatewayTaskEntry:
    out: UpdateWirelessGatewayTaskEntry = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("LoRaWAN") is not None:
        import capo_iot_wireless.types.lo_ra_wan_update_gateway_task_entry

        out["lo_ra_wan"] = (
            capo_iot_wireless.types.lo_ra_wan_update_gateway_task_entry._deserialize_json(
                data["LoRaWAN"]
            )
        )
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    return out
