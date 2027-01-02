"""Generated from Smithy shape ``com.amazonaws.bedrock#GetFoundationModelAvailabilityRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.bedrock_model_id


class GetFoundationModelAvailabilityRequest(TypedDict, closed=True):
    model_id: "capo_bedrock.types.bedrock_model_id.BedrockModelId"
    """<p>The model Id of the foundation model.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetFoundationModelAvailabilityRequest) -> dict:
    out: dict = {}
    return out
