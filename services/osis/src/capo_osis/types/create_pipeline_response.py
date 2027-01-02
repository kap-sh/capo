"""Generated from Smithy shape ``com.amazonaws.osis#CreatePipelineResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_osis.types.pipeline


class CreatePipelineResponse(TypedDict, closed=True):
    pipeline: NotRequired["capo_osis.types.pipeline.Pipeline"]
    """<p>Container for information about the created pipeline.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreatePipelineResponse:
    out: CreatePipelineResponse = {}  # type: ignore[typeddict-item]
    if data.get("Pipeline") is not None:
        import capo_osis.types.pipeline

        out["pipeline"] = capo_osis.types.pipeline._deserialize_json(data["Pipeline"])
    return out
