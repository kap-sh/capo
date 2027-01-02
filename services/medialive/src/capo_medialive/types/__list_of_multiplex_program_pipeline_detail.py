"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfMultiplexProgramPipelineDetail``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.multiplex_program_pipeline_detail

__listOfMultiplexProgramPipelineDetail: TypeAlias = list[
    "capo_medialive.types.multiplex_program_pipeline_detail.MultiplexProgramPipelineDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfMultiplexProgramPipelineDetail:
    import capo_medialive.types.multiplex_program_pipeline_detail

    out: __listOfMultiplexProgramPipelineDetail = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_medialive.types.multiplex_program_pipeline_detail._deserialize_json(
                item
            )
        )
    return out
