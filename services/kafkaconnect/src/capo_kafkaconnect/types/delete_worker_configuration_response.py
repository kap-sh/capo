"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#DeleteWorkerConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafkaconnect.types.__string
    import capo_kafkaconnect.types.worker_configuration_state


class DeleteWorkerConfigurationResponse(TypedDict, closed=True):
    worker_configuration_arn: NotRequired["capo_kafkaconnect.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the worker configuration that you requested to delete.</p>"""
    worker_configuration_state: NotRequired[
        "capo_kafkaconnect.types.worker_configuration_state.WorkerConfigurationState"
    ]
    """<p>The state of the worker configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteWorkerConfigurationResponse:
    out: DeleteWorkerConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("workerConfigurationArn") is not None:
        out["worker_configuration_arn"] = data["workerConfigurationArn"]
    if data.get("workerConfigurationState") is not None:
        out["worker_configuration_state"] = data["workerConfigurationState"]
    return out
