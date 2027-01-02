"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#PipelineOutputs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_observabilityadmin.types.pipeline_output

PipelineOutputs: TypeAlias = list[
    "capo_observabilityadmin.types.pipeline_output.PipelineOutput"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PipelineOutputs:
    import capo_observabilityadmin.types.pipeline_output

    out: PipelineOutputs = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_observabilityadmin.types.pipeline_output._deserialize_json(item)
        )
    return out
