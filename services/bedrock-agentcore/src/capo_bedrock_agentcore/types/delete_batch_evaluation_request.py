"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#DeleteBatchEvaluationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.batch_evaluation_id


class DeleteBatchEvaluationRequest(TypedDict, closed=True):
    batch_evaluation_id: (
        "capo_bedrock_agentcore.types.batch_evaluation_id.BatchEvaluationId"
    )
    """<p>The unique identifier of the batch evaluation to delete.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteBatchEvaluationRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteBatchEvaluationRequest:
    out: DeleteBatchEvaluationRequest = {}  # type: ignore[typeddict-item]
    if data.get("batchEvaluationId") is not None:
        out["batch_evaluation_id"] = data["batchEvaluationId"]
    else:
        out["batch_evaluation_id"] = ""
    return out
