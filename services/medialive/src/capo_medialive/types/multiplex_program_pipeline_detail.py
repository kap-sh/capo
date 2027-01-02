"""Generated from Smithy shape ``com.amazonaws.medialive#MultiplexProgramPipelineDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string


class MultiplexProgramPipelineDetail(TypedDict, closed=True):
    active_channel_pipeline: NotRequired["capo_medialive.types.__string.__string"]
    """Identifies the channel pipeline that is currently active for the pipeline (identified by PipelineId) in the multiplex."""
    pipeline_id: NotRequired["capo_medialive.types.__string.__string"]
    """Identifies a specific pipeline in the multiplex."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MultiplexProgramPipelineDetail:
    out: MultiplexProgramPipelineDetail = {}  # type: ignore[typeddict-item]
    if data.get("activeChannelPipeline") is not None:
        out["active_channel_pipeline"] = data["activeChannelPipeline"]
    if data.get("pipelineId") is not None:
        out["pipeline_id"] = data["pipelineId"]
    return out
