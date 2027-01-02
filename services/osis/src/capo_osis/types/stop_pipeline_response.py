"""Generated from Smithy shape ``com.amazonaws.osis#StopPipelineResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_osis.types.pipeline


class StopPipelineResponse(TypedDict, closed=True):
    pipeline: NotRequired["capo_osis.types.pipeline.Pipeline"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StopPipelineResponse:
    out: StopPipelineResponse = {}  # type: ignore[typeddict-item]
    if data.get("Pipeline") is not None:
        import capo_osis.types.pipeline

        out["pipeline"] = capo_osis.types.pipeline._deserialize_json(data["Pipeline"])
    return out
