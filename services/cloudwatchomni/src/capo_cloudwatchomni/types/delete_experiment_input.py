"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#DeleteExperimentInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.experiment_id


class DeleteExperimentInput(TypedDict, closed=True):
    experiment_id: "capo_cloudwatchomni.types.experiment_id.ExperimentId"
    """The ID of the experiment to delete."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteExperimentInput) -> dict:
    out: dict = {}
    out["experimentId"] = value["experiment_id"]
    return out
