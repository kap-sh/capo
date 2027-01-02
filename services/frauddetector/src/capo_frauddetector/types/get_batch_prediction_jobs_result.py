"""Generated from Smithy shape ``com.amazonaws.frauddetector#GetBatchPredictionJobsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.batch_prediction_list
    import capo_frauddetector.types.string


class GetBatchPredictionJobsResult(TypedDict, closed=True):
    batch_predictions: NotRequired[
        "capo_frauddetector.types.batch_prediction_list.BatchPredictionList"
    ]
    """<p>An array containing the details of each batch prediction job.</p>"""
    next_token: NotRequired["capo_frauddetector.types.string.string"]
    """<p>The next token for the subsequent request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetBatchPredictionJobsResult:
    out: GetBatchPredictionJobsResult = {}  # type: ignore[typeddict-item]
    if data.get("batchPredictions") is not None:
        import capo_frauddetector.types.batch_prediction_list

        out["batch_predictions"] = (
            capo_frauddetector.types.batch_prediction_list._deserialize_aws_json_1_1(
                data["batchPredictions"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
