"""Generated from Smithy shape ``com.amazonaws.osis#RevokePipelineEndpointConnectionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_osis.types.pipeline_arn


class RevokePipelineEndpointConnectionsResponse(TypedDict, closed=True):
    pipeline_arn: NotRequired["capo_osis.types.pipeline_arn.PipelineArn"]
    """<p>The Amazon Resource Name (ARN) of the pipeline from which endpoint connections were revoked.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RevokePipelineEndpointConnectionsResponse:
    out: RevokePipelineEndpointConnectionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("PipelineArn") is not None:
        out["pipeline_arn"] = data["PipelineArn"]
    return out
