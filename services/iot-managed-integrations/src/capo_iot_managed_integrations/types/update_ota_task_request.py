"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#UpdateOtaTaskRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.ota_description
    import capo_iot_managed_integrations.types.ota_task_configuration_id
    import capo_iot_managed_integrations.types.ota_task_id


class UpdateOtaTaskRequest(TypedDict, closed=True):
    identifier: "capo_iot_managed_integrations.types.ota_task_id.OtaTaskId"
    """<p>The over-the-air (OTA) task id.</p>"""
    description: NotRequired[
        "capo_iot_managed_integrations.types.ota_description.OtaDescription"
    ]
    """<p>The description of the over-the-air (OTA) task.</p>"""
    task_configuration_id: NotRequired[
        "capo_iot_managed_integrations.types.ota_task_configuration_id.OtaTaskConfigurationId"
    ]
    """<p>The identifier for the over-the-air (OTA) task configuration.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateOtaTaskRequest) -> dict:
    out: dict = {}
    if "description" in value:
        out["Description"] = value["description"]
    if "task_configuration_id" in value:
        out["TaskConfigurationId"] = value["task_configuration_id"]
    return out


def deserialize_json(data: dict) -> UpdateOtaTaskRequest:
    out: UpdateOtaTaskRequest = {}  # type: ignore[typeddict-item]
    if data.get("Identifier") is not None:
        out["identifier"] = data["Identifier"]
    else:
        out["identifier"] = ""
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("TaskConfigurationId") is not None:
        out["task_configuration_id"] = data["TaskConfigurationId"]
    return out
