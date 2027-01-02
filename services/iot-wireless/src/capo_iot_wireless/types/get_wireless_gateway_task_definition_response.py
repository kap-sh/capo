"""Generated from Smithy shape ``com.amazonaws.iotwireless#GetWirelessGatewayTaskDefinitionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.auto_create_tasks
    import capo_iot_wireless.types.update_wireless_gateway_task_create
    import capo_iot_wireless.types.wireless_gateway_task_definition_arn
    import capo_iot_wireless.types.wireless_gateway_task_name


class GetWirelessGatewayTaskDefinitionResponse(TypedDict, closed=True):
    auto_create_tasks: "capo_iot_wireless.types.auto_create_tasks.AutoCreateTasks"
    """<p>Whether to automatically create tasks using this task definition for all gateways with the specified current version. If <code>false</code>, the task must me created by calling <code>CreateWirelessGatewayTask</code>.</p>"""
    name: NotRequired[
        "capo_iot_wireless.types.wireless_gateway_task_name.WirelessGatewayTaskName"
    ]
    """<p>The name of the resource.</p>"""
    update: NotRequired[
        "capo_iot_wireless.types.update_wireless_gateway_task_create.UpdateWirelessGatewayTaskCreate"
    ]
    """<p>Information about the gateways to update.</p>"""
    arn: NotRequired[
        "capo_iot_wireless.types.wireless_gateway_task_definition_arn.WirelessGatewayTaskDefinitionArn"
    ]
    """<p>The Amazon Resource Name of the resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetWirelessGatewayTaskDefinitionResponse:
    out: GetWirelessGatewayTaskDefinitionResponse = {}  # type: ignore[typeddict-item]
    if data.get("AutoCreateTasks") is not None:
        out["auto_create_tasks"] = data["AutoCreateTasks"]
    else:
        out["auto_create_tasks"] = False
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Update") is not None:
        import capo_iot_wireless.types.update_wireless_gateway_task_create

        out["update"] = (
            capo_iot_wireless.types.update_wireless_gateway_task_create._deserialize_json(
                data["Update"]
            )
        )
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    return out
