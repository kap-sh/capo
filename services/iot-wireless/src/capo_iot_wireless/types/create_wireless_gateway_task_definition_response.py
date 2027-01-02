"""Generated from Smithy shape ``com.amazonaws.iotwireless#CreateWirelessGatewayTaskDefinitionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.wireless_gateway_task_definition_arn
    import capo_iot_wireless.types.wireless_gateway_task_definition_id


class CreateWirelessGatewayTaskDefinitionResponse(TypedDict, closed=True):
    id: NotRequired[
        "capo_iot_wireless.types.wireless_gateway_task_definition_id.WirelessGatewayTaskDefinitionId"
    ]
    """<p>The ID of the new wireless gateway task definition.</p>"""
    arn: NotRequired[
        "capo_iot_wireless.types.wireless_gateway_task_definition_arn.WirelessGatewayTaskDefinitionArn"
    ]
    """<p>The Amazon Resource Name of the resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateWirelessGatewayTaskDefinitionResponse:
    out: CreateWirelessGatewayTaskDefinitionResponse = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    return out
