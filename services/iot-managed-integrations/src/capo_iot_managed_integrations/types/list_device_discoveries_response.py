"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#ListDeviceDiscoveriesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.device_discovery_list_definition
    import capo_iot_managed_integrations.types.next_token


class ListDeviceDiscoveriesResponse(TypedDict, closed=True):
    items: NotRequired[
        "capo_iot_managed_integrations.types.device_discovery_list_definition.DeviceDiscoveryListDefinition"
    ]
    """<p>The list of device discovery jobs that match the specified criteria.</p>"""
    next_token: NotRequired["capo_iot_managed_integrations.types.next_token.NextToken"]
    """<p>A token used for pagination of results when there are more device discovery jobs than can be returned in a single response.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDeviceDiscoveriesResponse:
    out: ListDeviceDiscoveriesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Items") is not None:
        import capo_iot_managed_integrations.types.device_discovery_list_definition

        out["items"] = (
            capo_iot_managed_integrations.types.device_discovery_list_definition._deserialize_json(
                data["Items"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
