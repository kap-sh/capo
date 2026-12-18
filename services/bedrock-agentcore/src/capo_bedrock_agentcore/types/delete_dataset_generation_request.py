"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#DeleteDatasetGenerationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.dataset_generation_id
    import capo_bedrock_agentcore.types.dataset_id


class DeleteDatasetGenerationRequest(TypedDict, closed=True):
    dataset_id: "capo_bedrock_agentcore.types.dataset_id.DatasetId"
    """<p>The unique identifier of the dataset.</p>"""
    generation_id: (
        "capo_bedrock_agentcore.types.dataset_generation_id.DatasetGenerationId"
    )
    """<p>The unique identifier of the dataset generation.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteDatasetGenerationRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteDatasetGenerationRequest:
    out: DeleteDatasetGenerationRequest = {}  # type: ignore[typeddict-item]
    if data.get("datasetId") is not None:
        out["dataset_id"] = data["datasetId"]
    else:
        out["dataset_id"] = ""
    if data.get("generationId") is not None:
        out["generation_id"] = data["generationId"]
    else:
        out["generation_id"] = ""
    return out
