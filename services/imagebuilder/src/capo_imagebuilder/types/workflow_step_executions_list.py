"""Generated from Smithy shape ``com.amazonaws.imagebuilder#WorkflowStepExecutionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_imagebuilder.types.workflow_step_metadata

WorkflowStepExecutionsList: TypeAlias = list[
    "capo_imagebuilder.types.workflow_step_metadata.WorkflowStepMetadata"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> WorkflowStepExecutionsList:
    import capo_imagebuilder.types.workflow_step_metadata

    out: WorkflowStepExecutionsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_imagebuilder.types.workflow_step_metadata._deserialize_json(item)
        )
    return out
