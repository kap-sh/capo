"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#CreateOtaTaskResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.ota_description
    import capo_iot_managed_integrations.types.ota_task_arn
    import capo_iot_managed_integrations.types.ota_task_id


class CreateOtaTaskResponse(TypedDict, closed=True):
    task_id: NotRequired["capo_iot_managed_integrations.types.ota_task_id.OtaTaskId"]
    """<p>The identifier of the over-the-air (OTA) task.</p>"""
    task_arn: NotRequired["capo_iot_managed_integrations.types.ota_task_arn.OtaTaskArn"]
    """<p>The Amazon Resource Name (ARN) of the over-the-air (OTA) task.</p>"""
    description: NotRequired[
        "capo_iot_managed_integrations.types.ota_description.OtaDescription"
    ]
    """<p>A description of the over-the-air (OTA) task.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateOtaTaskResponse:
    out: CreateOtaTaskResponse = {}  # type: ignore[typeddict-item]
    if data.get("TaskId") is not None:
        out["task_id"] = data["TaskId"]
    if data.get("TaskArn") is not None:
        out["task_arn"] = data["TaskArn"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    return out
