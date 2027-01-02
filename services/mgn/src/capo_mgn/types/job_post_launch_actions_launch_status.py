"""Generated from Smithy shape ``com.amazonaws.mgn#JobPostLaunchActionsLaunchStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.bounded_string
    import capo_mgn.types.post_launch_action_execution_status
    import capo_mgn.types.ssm_document
    import capo_mgn.types.ssm_document_type


class JobPostLaunchActionsLaunchStatus(TypedDict, closed=True):
    ssm_document: NotRequired["capo_mgn.types.ssm_document.SsmDocument"]
    """<p>AWS Systems Manager's Document of the Job Post Launch Actions.</p>"""
    ssm_document_type: NotRequired["capo_mgn.types.ssm_document_type.SsmDocumentType"]
    """<p>AWS Systems Manager Document type.</p>"""
    execution_id: NotRequired["capo_mgn.types.bounded_string.BoundedString"]
    """<p>AWS Systems Manager Document's execution ID of the Job Post Launch Actions.</p>"""
    execution_status: NotRequired[
        "capo_mgn.types.post_launch_action_execution_status.PostLaunchActionExecutionStatus"
    ]
    """<p>AWS Systems Manager Document's execution status.</p>"""
    failure_reason: NotRequired["capo_mgn.types.bounded_string.BoundedString"]
    """<p>AWS Systems Manager Document's failure reason.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> JobPostLaunchActionsLaunchStatus:
    out: JobPostLaunchActionsLaunchStatus = {}  # type: ignore[typeddict-item]
    if data.get("ssmDocument") is not None:
        import capo_mgn.types.ssm_document

        out["ssm_document"] = capo_mgn.types.ssm_document._deserialize_json(
            data["ssmDocument"]
        )
    if data.get("ssmDocumentType") is not None:
        out["ssm_document_type"] = data["ssmDocumentType"]
    if data.get("executionID") is not None:
        out["execution_id"] = data["executionID"]
    if data.get("executionStatus") is not None:
        out["execution_status"] = data["executionStatus"]
    if data.get("failureReason") is not None:
        out["failure_reason"] = data["failureReason"]
    return out
