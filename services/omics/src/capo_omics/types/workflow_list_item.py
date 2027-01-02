"""Generated from Smithy shape ``com.amazonaws.omics#WorkflowListItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.workflow_arn
    import capo_omics.types.workflow_digest
    import capo_omics.types.workflow_id
    import capo_omics.types.workflow_metadata
    import capo_omics.types.workflow_name
    import capo_omics.types.workflow_status
    import capo_omics.types.workflow_timestamp
    import capo_omics.types.workflow_type


class WorkflowListItem(TypedDict, closed=True):
    arn: NotRequired["capo_omics.types.workflow_arn.WorkflowArn"]
    """<p>The workflow's ARN.</p>"""
    id: NotRequired["capo_omics.types.workflow_id.WorkflowId"]
    """<p>The workflow's ID.</p>"""
    name: NotRequired["capo_omics.types.workflow_name.WorkflowName"]
    """<p>The workflow's name.</p>"""
    status: NotRequired["capo_omics.types.workflow_status.WorkflowStatus"]
    """<p>The workflow's status.</p>"""
    type: NotRequired["capo_omics.types.workflow_type.WorkflowType"]
    """<p>The workflow's type.</p>"""
    digest: NotRequired["capo_omics.types.workflow_digest.WorkflowDigest"]
    """<p>The workflow's digest.</p>"""
    creation_time: NotRequired["capo_omics.types.workflow_timestamp.WorkflowTimestamp"]
    """<p>When the workflow was created.</p>"""
    metadata: NotRequired["capo_omics.types.workflow_metadata.WorkflowMetadata"]
    """<p> Any metadata available for workflow. The information listed may vary depending on the workflow, and there may also be no metadata to return. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> WorkflowListItem:
    out: WorkflowListItem = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("type") is not None:
        out["type"] = data["type"]
    if data.get("digest") is not None:
        out["digest"] = data["digest"]
    if data.get("creationTime") is not None:
        import capo_omics.types.workflow_timestamp

        out["creation_time"] = capo_omics.types.workflow_timestamp._deserialize_json(
            data["creationTime"]
        )
    if data.get("metadata") is not None:
        import capo_omics.types.workflow_metadata

        out["metadata"] = capo_omics.types.workflow_metadata._deserialize_json(
            data["metadata"]
        )
    return out
