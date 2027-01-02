"""Generated from Smithy shape ``com.amazonaws.osis#PipelineEndpointsSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_osis.types.pipeline_endpoint

PipelineEndpointsSummaryList: TypeAlias = list[
    "capo_osis.types.pipeline_endpoint.PipelineEndpoint"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PipelineEndpointsSummaryList:
    import capo_osis.types.pipeline_endpoint

    out: PipelineEndpointsSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_osis.types.pipeline_endpoint._deserialize_json(item))
    return out
