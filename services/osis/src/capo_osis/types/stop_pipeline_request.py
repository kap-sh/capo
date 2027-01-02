"""Generated from Smithy shape ``com.amazonaws.osis#StopPipelineRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_osis.types.pipeline_name


class StopPipelineRequest(TypedDict, closed=True):
    pipeline_name: "capo_osis.types.pipeline_name.PipelineName"
    """<p>The name of the pipeline to stop.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StopPipelineRequest) -> dict:
    out: dict = {}
    return out
