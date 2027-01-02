"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#ListOtaTaskConfigurationsResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.next_token
    import capo_iot_managed_integrations.types.ota_task_configuration_list_definition


class ListOtaTaskConfigurationsResponse(TypedDict, closed=True):
    items: NotRequired[
        "capo_iot_managed_integrations.types.ota_task_configuration_list_definition.OtaTaskConfigurationListDefinition"
    ]
    """<p>The list of the over-the-air (OTA) task configurations.</p>"""
    next_token: NotRequired["capo_iot_managed_integrations.types.next_token.NextToken"]
    """<p>A token that can be used to retrieve the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListOtaTaskConfigurationsResponse:
    out: ListOtaTaskConfigurationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Items") is not None:
        import capo_iot_managed_integrations.types.ota_task_configuration_list_definition

        out["items"] = (
            capo_iot_managed_integrations.types.ota_task_configuration_list_definition._deserialize_json(
                data["Items"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


def _redact_sensitive(value: ListOtaTaskConfigurationsResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "items" in value:
        import capo_iot_managed_integrations.types.ota_task_configuration_list_definition

        out["items"] = (
            capo_iot_managed_integrations.types.ota_task_configuration_list_definition._redact_sensitive(
                value["items"]
            )
        )
    return out
