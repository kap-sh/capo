"""Generated from Smithy shape ``com.amazonaws.glue#WorkflowRuns``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.workflow_run

WorkflowRuns: TypeAlias = list["capo_glue.types.workflow_run.WorkflowRun"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> WorkflowRuns:
    import capo_glue.types.workflow_run

    out: WorkflowRuns = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.workflow_run._deserialize_aws_json_1_1(item))
    return out
