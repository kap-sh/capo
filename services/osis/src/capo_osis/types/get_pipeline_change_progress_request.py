"""Generated from Smithy shape ``com.amazonaws.osis#GetPipelineChangeProgressRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_osis.types.pipeline_name


class GetPipelineChangeProgressRequest(TypedDict, closed=True):
    pipeline_name: "capo_osis.types.pipeline_name.PipelineName"
    """<p>The name of the pipeline.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetPipelineChangeProgressRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetPipelineChangeProgressRequest:
    out: GetPipelineChangeProgressRequest = {}  # type: ignore[typeddict-item]
    if data.get("PipelineName") is not None:
        out["pipeline_name"] = data["PipelineName"]
    else:
        out["pipeline_name"] = ""
    return out
