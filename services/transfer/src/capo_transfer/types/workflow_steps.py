"""Generated from Smithy shape ``com.amazonaws.transfer#WorkflowSteps``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transfer.types.workflow_step

WorkflowSteps: TypeAlias = list["capo_transfer.types.workflow_step.WorkflowStep"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: WorkflowSteps) -> list:
    import capo_transfer.types.workflow_step

    out: list = []
    for item in value:
        out.append(capo_transfer.types.workflow_step._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> WorkflowSteps:
    import capo_transfer.types.workflow_step

    out: WorkflowSteps = []
    for item in data:
        if item is None:
            continue
        out.append(capo_transfer.types.workflow_step._deserialize_aws_json_1_1(item))
    return out
