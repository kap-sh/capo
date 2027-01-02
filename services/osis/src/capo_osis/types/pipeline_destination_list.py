"""Generated from Smithy shape ``com.amazonaws.osis#PipelineDestinationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_osis.types.pipeline_destination

PipelineDestinationList: TypeAlias = list[
    "capo_osis.types.pipeline_destination.PipelineDestination"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PipelineDestinationList:
    import capo_osis.types.pipeline_destination

    out: PipelineDestinationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_osis.types.pipeline_destination._deserialize_json(item))
    return out
