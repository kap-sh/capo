"""Generated from Smithy shape ``com.amazonaws.iotwireless#CreateWirelessGatewayTaskResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.wireless_gateway_task_definition_id
    import capo_iot_wireless.types.wireless_gateway_task_status


class CreateWirelessGatewayTaskResponse(TypedDict, closed=True):
    wireless_gateway_task_definition_id: NotRequired[
        "capo_iot_wireless.types.wireless_gateway_task_definition_id.WirelessGatewayTaskDefinitionId"
    ]
    """<p>The ID of the WirelessGatewayTaskDefinition.</p>"""
    status: NotRequired[
        "capo_iot_wireless.types.wireless_gateway_task_status.WirelessGatewayTaskStatus"
    ]
    """<p>The status of the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateWirelessGatewayTaskResponse:
    out: CreateWirelessGatewayTaskResponse = {}  # type: ignore[typeddict-item]
    if data.get("WirelessGatewayTaskDefinitionId") is not None:
        out["wireless_gateway_task_definition_id"] = data[
            "WirelessGatewayTaskDefinitionId"
        ]
    if data.get("Status") is not None:
        import capo_iot_wireless.types.wireless_gateway_task_status

        out["status"] = (
            capo_iot_wireless.types.wireless_gateway_task_status._deserialize_json(
                data["Status"]
            )
        )
    return out
