"""Generated from Smithy shape ``com.amazonaws.imagebuilder#WorkflowStepExecutionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_imagebuilder.types.workflow_step_execution

WorkflowStepExecutionList: TypeAlias = list[
    "capo_imagebuilder.types.workflow_step_execution.WorkflowStepExecution"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> WorkflowStepExecutionList:
    import capo_imagebuilder.types.workflow_step_execution

    out: WorkflowStepExecutionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_imagebuilder.types.workflow_step_execution._deserialize_json(item)
        )
    return out
