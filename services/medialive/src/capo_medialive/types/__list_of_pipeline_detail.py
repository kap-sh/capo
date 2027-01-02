"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfPipelineDetail``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.pipeline_detail

__listOfPipelineDetail: TypeAlias = list[
    "capo_medialive.types.pipeline_detail.PipelineDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfPipelineDetail:
    import capo_medialive.types.pipeline_detail

    out: __listOfPipelineDetail = []
    for item in data:
        if item is None:
            continue
        out.append(capo_medialive.types.pipeline_detail._deserialize_json(item))
    return out
