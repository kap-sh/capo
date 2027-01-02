"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#WorkerConfigurationDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafkaconnect.types.__long
    import capo_kafkaconnect.types.__string


class WorkerConfigurationDescription(TypedDict, closed=True):
    revision: "capo_kafkaconnect.types.__long.__long"
    """<p>The revision of the worker configuration.</p>"""
    worker_configuration_arn: NotRequired["capo_kafkaconnect.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the worker configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> WorkerConfigurationDescription:
    out: WorkerConfigurationDescription = {}  # type: ignore[typeddict-item]
    if data.get("revision") is not None:
        out["revision"] = data["revision"]
    else:
        out["revision"] = 0
    if data.get("workerConfigurationArn") is not None:
        out["worker_configuration_arn"] = data["workerConfigurationArn"]
    return out
