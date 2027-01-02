"""Generated from Smithy shape ``com.amazonaws.qconnect#GenerativeReference``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qconnect.types.llm_model_id
    import capo_qconnect.types.uuid


class GenerativeReference(TypedDict, closed=True):
    model_id: NotRequired["capo_qconnect.types.llm_model_id.LlmModelId"]
    """<p>The identifier of the LLM model. </p>"""
    generation_id: NotRequired["capo_qconnect.types.uuid.Uuid"]
    """<p> The identifier of the LLM model. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GenerativeReference:
    out: GenerativeReference = {}  # type: ignore[typeddict-item]
    if data.get("modelId") is not None:
        out["model_id"] = data["modelId"]
    if data.get("generationId") is not None:
        out["generation_id"] = data["generationId"]
    return out
