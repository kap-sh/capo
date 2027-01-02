"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#CreateOtaTaskConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.ota_task_configuration_id


class CreateOtaTaskConfigurationResponse(TypedDict, closed=True):
    task_configuration_id: NotRequired[
        "capo_iot_managed_integrations.types.ota_task_configuration_id.OtaTaskConfigurationId"
    ]
    """<p>The identifier of the over-the-air (OTA) task configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateOtaTaskConfigurationResponse:
    out: CreateOtaTaskConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("TaskConfigurationId") is not None:
        out["task_configuration_id"] = data["TaskConfigurationId"]
    return out
