"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#ListOtaTasksResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.ota_next_token
    import capo_iot_managed_integrations.types.ota_task_list_definition


class ListOtaTasksResponse(TypedDict, closed=True):
    tasks: NotRequired[
        "capo_iot_managed_integrations.types.ota_task_list_definition.OtaTaskListDefinition"
    ]
    """<p>A list of all of the over-the-air (OTA) tasks.</p>"""
    next_token: NotRequired[
        "capo_iot_managed_integrations.types.ota_next_token.OtaNextToken"
    ]
    """<p>A token that can be used to retrieve the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListOtaTasksResponse:
    out: ListOtaTasksResponse = {}  # type: ignore[typeddict-item]
    if data.get("Tasks") is not None:
        import capo_iot_managed_integrations.types.ota_task_list_definition

        out["tasks"] = (
            capo_iot_managed_integrations.types.ota_task_list_definition._deserialize_json(
                data["Tasks"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
