"""Generated from Smithy shape ``com.amazonaws.transfer#OnUploadWorkflowDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transfer.types.workflow_detail

OnUploadWorkflowDetails: TypeAlias = list[
    "capo_transfer.types.workflow_detail.WorkflowDetail"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OnUploadWorkflowDetails) -> list:
    import capo_transfer.types.workflow_detail

    out: list = []
    for item in value:
        out.append(capo_transfer.types.workflow_detail._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> OnUploadWorkflowDetails:
    import capo_transfer.types.workflow_detail

    out: OnUploadWorkflowDetails = []
    for item in data:
        if item is None:
            continue
        out.append(capo_transfer.types.workflow_detail._deserialize_aws_json_1_1(item))
    return out
