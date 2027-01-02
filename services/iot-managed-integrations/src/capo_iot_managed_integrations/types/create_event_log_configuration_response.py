"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#CreateEventLogConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.log_configuration_id


class CreateEventLogConfigurationResponse(TypedDict, closed=True):
    id: NotRequired[
        "capo_iot_managed_integrations.types.log_configuration_id.LogConfigurationId"
    ]
    """<p>The identifier of the event log configuration request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateEventLogConfigurationResponse:
    out: CreateEventLogConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    return out
