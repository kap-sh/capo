"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#DeleteExperimentRunInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.experiment_id
    import capo_cloudwatchomni.types.experiment_run_id


class DeleteExperimentRunInput(TypedDict, closed=True):
    experiment_id: "capo_cloudwatchomni.types.experiment_id.ExperimentId"
    """The ID of the experiment the run belongs to. The experiment must exist."""
    run_id: "capo_cloudwatchomni.types.experiment_run_id.ExperimentRunId"
    """The ID of the run to delete."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DeleteExperimentRunInput) -> dict:
    out: dict = {}
    out["experimentId"] = value["experiment_id"]
    out["runId"] = value["run_id"]
    return out


def deserialize_cbor(data: dict) -> DeleteExperimentRunInput:
    out: DeleteExperimentRunInput = {}  # type: ignore[typeddict-item]
    if data.get("experimentId") is not None:
        out["experiment_id"] = data["experimentId"]
    else:
        out["experiment_id"] = ""
    if data.get("runId") is not None:
        out["run_id"] = data["runId"]
    else:
        out["run_id"] = ""
    return out
