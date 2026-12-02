"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#GetExperimentInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.experiment_id


class GetExperimentInput(TypedDict, closed=True):
    experiment_id: "capo_cloudwatchomni.types.experiment_id.ExperimentId"
    """The ID of the experiment."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetExperimentInput) -> dict:
    out: dict = {}
    out["experimentId"] = value["experiment_id"]
    return out


def deserialize_cbor(data: dict) -> GetExperimentInput:
    out: GetExperimentInput = {}  # type: ignore[typeddict-item]
    if data.get("experimentId") is not None:
        out["experiment_id"] = data["experimentId"]
    else:
        out["experiment_id"] = ""
    return out
