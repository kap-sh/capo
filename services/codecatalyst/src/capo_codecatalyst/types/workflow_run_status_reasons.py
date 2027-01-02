"""Generated from Smithy shape ``com.amazonaws.codecatalyst#WorkflowRunStatusReasons``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecatalyst.types.workflow_run_status_reason

WorkflowRunStatusReasons: TypeAlias = list[
    "capo_codecatalyst.types.workflow_run_status_reason.WorkflowRunStatusReason"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> WorkflowRunStatusReasons:
    import capo_codecatalyst.types.workflow_run_status_reason

    out: WorkflowRunStatusReasons = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codecatalyst.types.workflow_run_status_reason._deserialize_json(item)
        )
    return out
