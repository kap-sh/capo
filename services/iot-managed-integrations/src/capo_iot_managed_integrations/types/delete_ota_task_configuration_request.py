"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#DeleteOtaTaskConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.ota_task_configuration_id


class DeleteOtaTaskConfigurationRequest(TypedDict, closed=True):
    identifier: "capo_iot_managed_integrations.types.ota_task_configuration_id.OtaTaskConfigurationId"
    """<p>The identifier of the over-the-air (OTA) task configuration.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteOtaTaskConfigurationRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteOtaTaskConfigurationRequest:
    out: DeleteOtaTaskConfigurationRequest = {}  # type: ignore[typeddict-item]
    if data.get("Identifier") is not None:
        out["identifier"] = data["Identifier"]
    else:
        out["identifier"] = ""
    return out
