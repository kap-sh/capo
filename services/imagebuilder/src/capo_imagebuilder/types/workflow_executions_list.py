"""Generated from Smithy shape ``com.amazonaws.imagebuilder#WorkflowExecutionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_imagebuilder.types.workflow_execution_metadata

WorkflowExecutionsList: TypeAlias = list[
    "capo_imagebuilder.types.workflow_execution_metadata.WorkflowExecutionMetadata"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> WorkflowExecutionsList:
    import capo_imagebuilder.types.workflow_execution_metadata

    out: WorkflowExecutionsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_imagebuilder.types.workflow_execution_metadata._deserialize_json(item)
        )
    return out
