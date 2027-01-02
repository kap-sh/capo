"""Generated from Smithy shape ``com.amazonaws.iotwireless#GetWirelessGatewayTaskResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.iso_date_time_string
    import capo_iot_wireless.types.wireless_gateway_id
    import capo_iot_wireless.types.wireless_gateway_task_definition_id
    import capo_iot_wireless.types.wireless_gateway_task_status


class GetWirelessGatewayTaskResponse(TypedDict, closed=True):
    wireless_gateway_id: NotRequired[
        "capo_iot_wireless.types.wireless_gateway_id.WirelessGatewayId"
    ]
    """<p>The ID of the wireless gateway.</p>"""
    wireless_gateway_task_definition_id: NotRequired[
        "capo_iot_wireless.types.wireless_gateway_task_definition_id.WirelessGatewayTaskDefinitionId"
    ]
    """<p>The ID of the WirelessGatewayTask.</p>"""
    last_uplink_received_at: NotRequired[
        "capo_iot_wireless.types.iso_date_time_string.ISODateTimeString"
    ]
    """<p>The date and time when the most recent uplink was received.</p> <note> <p>This value is only valid for 3 months.</p> </note>"""
    task_created_at: NotRequired[
        "capo_iot_wireless.types.iso_date_time_string.ISODateTimeString"
    ]
    """<p>The date and time when the task was created.</p>"""
    status: NotRequired[
        "capo_iot_wireless.types.wireless_gateway_task_status.WirelessGatewayTaskStatus"
    ]
    """<p>The status of the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetWirelessGatewayTaskResponse:
    out: GetWirelessGatewayTaskResponse = {}  # type: ignore[typeddict-item]
    if data.get("WirelessGatewayId") is not None:
        out["wireless_gateway_id"] = data["WirelessGatewayId"]
    if data.get("WirelessGatewayTaskDefinitionId") is not None:
        out["wireless_gateway_task_definition_id"] = data[
            "WirelessGatewayTaskDefinitionId"
        ]
    if data.get("LastUplinkReceivedAt") is not None:
        out["last_uplink_received_at"] = data["LastUplinkReceivedAt"]
    if data.get("TaskCreatedAt") is not None:
        out["task_created_at"] = data["TaskCreatedAt"]
    if data.get("Status") is not None:
        import capo_iot_wireless.types.wireless_gateway_task_status

        out["status"] = (
            capo_iot_wireless.types.wireless_gateway_task_status._deserialize_json(
                data["Status"]
            )
        )
    return out
