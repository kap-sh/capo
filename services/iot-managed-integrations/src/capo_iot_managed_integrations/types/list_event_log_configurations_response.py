"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#ListEventLogConfigurationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.event_log_configuration_list_definition
    import capo_iot_managed_integrations.types.next_token


class ListEventLogConfigurationsResponse(TypedDict, closed=True):
    event_log_configuration_list: NotRequired[
        "capo_iot_managed_integrations.types.event_log_configuration_list_definition.EventLogConfigurationListDefinition"
    ]
    """<p>A list of each event log configuration and pertinent information.</p>"""
    next_token: NotRequired["capo_iot_managed_integrations.types.next_token.NextToken"]
    """<p>A token that can be used to retrieve the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListEventLogConfigurationsResponse:
    out: ListEventLogConfigurationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("EventLogConfigurationList") is not None:
        import capo_iot_managed_integrations.types.event_log_configuration_list_definition

        out["event_log_configuration_list"] = (
            capo_iot_managed_integrations.types.event_log_configuration_list_definition._deserialize_json(
                data["EventLogConfigurationList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
