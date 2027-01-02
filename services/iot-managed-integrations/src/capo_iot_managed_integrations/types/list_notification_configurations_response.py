"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#ListNotificationConfigurationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.next_token
    import capo_iot_managed_integrations.types.notification_configuration_list_definition


class ListNotificationConfigurationsResponse(TypedDict, closed=True):
    notification_configuration_list: NotRequired[
        "capo_iot_managed_integrations.types.notification_configuration_list_definition.NotificationConfigurationListDefinition"
    ]
    """<p>The list of notification configurations.</p>"""
    next_token: NotRequired["capo_iot_managed_integrations.types.next_token.NextToken"]
    """<p>A token that can be used to retrieve the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListNotificationConfigurationsResponse:
    out: ListNotificationConfigurationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NotificationConfigurationList") is not None:
        import capo_iot_managed_integrations.types.notification_configuration_list_definition

        out["notification_configuration_list"] = (
            capo_iot_managed_integrations.types.notification_configuration_list_definition._deserialize_json(
                data["NotificationConfigurationList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
