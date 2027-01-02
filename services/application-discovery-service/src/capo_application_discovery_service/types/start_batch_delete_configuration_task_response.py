"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#StartBatchDeleteConfigurationTaskResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_discovery_service.types.uuid


class StartBatchDeleteConfigurationTaskResponse(TypedDict, closed=True):
    task_id: NotRequired["capo_application_discovery_service.types.uuid.UUID"]
    """<p> The unique identifier associated with the newly started deletion task. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StartBatchDeleteConfigurationTaskResponse:
    out: StartBatchDeleteConfigurationTaskResponse = {}  # type: ignore[typeddict-item]
    if data.get("taskId") is not None:
        out["task_id"] = data["taskId"]
    return out
