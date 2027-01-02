"""Generated from Smithy shape ``com.amazonaws.machinelearning#GetBatchPredictionInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_machine_learning.types.entity_id


class GetBatchPredictionInput(TypedDict, closed=True):
    batch_prediction_id: "capo_machine_learning.types.entity_id.EntityId"
    """<p>An ID assigned to the <code>BatchPrediction</code> at creation.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetBatchPredictionInput) -> dict:
    out: dict = {}
    out["BatchPredictionId"] = value["batch_prediction_id"]
    return out
