"""Generated from Smithy shape ``com.amazonaws.iotwireless#ListWirelessGatewayTaskDefinitionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.next_token
    import capo_iot_wireless.types.wireless_gateway_task_definition_list


class ListWirelessGatewayTaskDefinitionsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_iot_wireless.types.next_token.NextToken"]
    """<p>The token to use to get the next set of results, or <b>null</b> if there are no additional results.</p>"""
    task_definitions: NotRequired[
        "capo_iot_wireless.types.wireless_gateway_task_definition_list.WirelessGatewayTaskDefinitionList"
    ]
    """<p>The list of task definitions.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListWirelessGatewayTaskDefinitionsResponse:
    out: ListWirelessGatewayTaskDefinitionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("TaskDefinitions") is not None:
        import capo_iot_wireless.types.wireless_gateway_task_definition_list

        out["task_definitions"] = (
            capo_iot_wireless.types.wireless_gateway_task_definition_list._deserialize_json(
                data["TaskDefinitions"]
            )
        )
    return out
