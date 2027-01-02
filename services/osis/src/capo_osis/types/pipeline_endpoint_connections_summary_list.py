"""Generated from Smithy shape ``com.amazonaws.osis#PipelineEndpointConnectionsSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_osis.types.pipeline_endpoint_connection

PipelineEndpointConnectionsSummaryList: TypeAlias = list[
    "capo_osis.types.pipeline_endpoint_connection.PipelineEndpointConnection"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PipelineEndpointConnectionsSummaryList:
    import capo_osis.types.pipeline_endpoint_connection

    out: PipelineEndpointConnectionsSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_osis.types.pipeline_endpoint_connection._deserialize_json(item))
    return out
