"""Generated from Smithy shape ``com.amazonaws.omics#WorkflowVersionListItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.workflow_digest
    import capo_omics.types.workflow_id
    import capo_omics.types.workflow_metadata
    import capo_omics.types.workflow_status
    import capo_omics.types.workflow_timestamp
    import capo_omics.types.workflow_type
    import capo_omics.types.workflow_version_arn
    import capo_omics.types.workflow_version_description
    import capo_omics.types.workflow_version_name


class WorkflowVersionListItem(TypedDict, closed=True):
    arn: NotRequired["capo_omics.types.workflow_version_arn.WorkflowVersionArn"]
    """<p>ARN of the workflow version.</p>"""
    workflow_id: NotRequired["capo_omics.types.workflow_id.WorkflowId"]
    """<p>The workflow's ID.</p>"""
    version_name: NotRequired[
        "capo_omics.types.workflow_version_name.WorkflowVersionName"
    ]
    """<p>The name of the workflow version.</p>"""
    description: NotRequired[
        "capo_omics.types.workflow_version_description.WorkflowVersionDescription"
    ]
    """<p>The description of the workflow version.</p>"""
    status: NotRequired["capo_omics.types.workflow_status.WorkflowStatus"]
    """<p>The status of the workflow version.</p>"""
    type: NotRequired["capo_omics.types.workflow_type.WorkflowType"]
    """<p>The type of the workflow version.</p>"""
    digest: NotRequired["capo_omics.types.workflow_digest.WorkflowDigest"]
    """<p>The digist of the workflow version.</p>"""
    creation_time: NotRequired["capo_omics.types.workflow_timestamp.WorkflowTimestamp"]
    """<p>The creation time of the workflow version.</p>"""
    metadata: NotRequired["capo_omics.types.workflow_metadata.WorkflowMetadata"]
    """<p>Metadata for the workflow version.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> WorkflowVersionListItem:
    out: WorkflowVersionListItem = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("workflowId") is not None:
        out["workflow_id"] = data["workflowId"]
    if data.get("versionName") is not None:
        out["version_name"] = data["versionName"]
    if data.get("description") is not None:
        out["description"] = data["description"]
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
