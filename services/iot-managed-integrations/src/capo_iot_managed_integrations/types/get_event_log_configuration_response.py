"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#GetEventLogConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.log_configuration_id
    import capo_iot_managed_integrations.types.log_level
    import capo_iot_managed_integrations.types.smart_home_resource_id
    import capo_iot_managed_integrations.types.smart_home_resource_type


class GetEventLogConfigurationResponse(TypedDict, closed=True):
    id: NotRequired[
        "capo_iot_managed_integrations.types.log_configuration_id.LogConfigurationId"
    ]
    """<p>The identifier of the event log configuration.</p>"""
    resource_type: NotRequired[
        "capo_iot_managed_integrations.types.smart_home_resource_type.SmartHomeResourceType"
    ]
    """<p>The type of resource for the event log configuration.</p>"""
    resource_id: NotRequired[
        "capo_iot_managed_integrations.types.smart_home_resource_id.SmartHomeResourceId"
    ]
    """<p>The identifier of the resource for the event log configuration.</p>"""
    event_log_level: NotRequired[
        "capo_iot_managed_integrations.types.log_level.LogLevel"
    ]
    """<p>The logging level for the event log configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetEventLogConfigurationResponse:
    out: GetEventLogConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("ResourceType") is not None:
        out["resource_type"] = data["ResourceType"]
    if data.get("ResourceId") is not None:
        out["resource_id"] = data["ResourceId"]
    if data.get("EventLogLevel") is not None:
        import capo_iot_managed_integrations.types.log_level

        out["event_log_level"] = (
            capo_iot_managed_integrations.types.log_level._deserialize_json(
                data["EventLogLevel"]
            )
        )
    return out
