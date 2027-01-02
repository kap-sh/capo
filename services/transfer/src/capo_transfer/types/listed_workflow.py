"""Generated from Smithy shape ``com.amazonaws.transfer#ListedWorkflow``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transfer.types.arn
    import capo_transfer.types.workflow_description
    import capo_transfer.types.workflow_id


class ListedWorkflow(TypedDict, closed=True):
    workflow_id: NotRequired["capo_transfer.types.workflow_id.WorkflowId"]
    """<p>A unique identifier for the workflow.</p>"""
    description: NotRequired[
        "capo_transfer.types.workflow_description.WorkflowDescription"
    ]
    """<p>Specifies the text description for the workflow.</p>"""
    arn: NotRequired["capo_transfer.types.arn.Arn"]
    """<p>Specifies the unique Amazon Resource Name (ARN) for the workflow.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListedWorkflow:
    out: ListedWorkflow = {}  # type: ignore[typeddict-item]
    if data.get("WorkflowId") is not None:
        out["workflow_id"] = data["WorkflowId"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    return out
