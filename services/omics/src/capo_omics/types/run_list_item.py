"""Generated from Smithy shape ``com.amazonaws.omics#RunListItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.batch_id
    import capo_omics.types.run_arn
    import capo_omics.types.run_id
    import capo_omics.types.run_name
    import capo_omics.types.run_status
    import capo_omics.types.run_timestamp
    import capo_omics.types.storage_type
    import capo_omics.types.workflow_id
    import capo_omics.types.workflow_name
    import capo_omics.types.workflow_version_name


class RunListItem(TypedDict, closed=True):
    arn: NotRequired["capo_omics.types.run_arn.RunArn"]
    """<p>The run's ARN.</p>"""
    id: NotRequired["capo_omics.types.run_id.RunId"]
    """<p>The run's ID.</p>"""
    status: NotRequired["capo_omics.types.run_status.RunStatus"]
    """<p>The run's status.</p>"""
    workflow_id: NotRequired["capo_omics.types.workflow_id.WorkflowId"]
    """<p>The run's workflow ID.</p>"""
    batch_id: NotRequired["capo_omics.types.batch_id.BatchId"]
    """<p>The run's batch ID.</p>"""
    name: NotRequired["capo_omics.types.run_name.RunName"]
    """<p>The run's name.</p>"""
    priority: NotRequired["int"]
    """<p>The run's priority.</p>"""
    storage_capacity: NotRequired["int"]
    """<p>The run's storage capacity in gibibytes. For dynamic storage, after the run has completed, this value is the maximum amount of storage used during the run.</p>"""
    creation_time: NotRequired["capo_omics.types.run_timestamp.RunTimestamp"]
    """<p>When the run was created.</p>"""
    start_time: NotRequired["capo_omics.types.run_timestamp.RunTimestamp"]
    """<p>When the run started.</p>"""
    stop_time: NotRequired["capo_omics.types.run_timestamp.RunTimestamp"]
    """<p>When the run stopped.</p>"""
    storage_type: NotRequired["capo_omics.types.storage_type.StorageType"]
    """<p>The run's storage type.</p>"""
    workflow_version_name: NotRequired[
        "capo_omics.types.workflow_version_name.WorkflowVersionName"
    ]
    """<p>The name of the workflow version.</p>"""
    workflow_name: NotRequired["capo_omics.types.workflow_name.WorkflowName"]
    """<p>The name of the workflow.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RunListItem:
    out: RunListItem = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("workflowId") is not None:
        out["workflow_id"] = data["workflowId"]
    if data.get("batchId") is not None:
        out["batch_id"] = data["batchId"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("priority") is not None:
        out["priority"] = data["priority"]
    if data.get("storageCapacity") is not None:
        out["storage_capacity"] = data["storageCapacity"]
    if data.get("creationTime") is not None:
        import capo_omics.types.run_timestamp

        out["creation_time"] = capo_omics.types.run_timestamp._deserialize_json(
            data["creationTime"]
        )
    if data.get("startTime") is not None:
        import capo_omics.types.run_timestamp

        out["start_time"] = capo_omics.types.run_timestamp._deserialize_json(
            data["startTime"]
        )
    if data.get("stopTime") is not None:
        import capo_omics.types.run_timestamp

        out["stop_time"] = capo_omics.types.run_timestamp._deserialize_json(
            data["stopTime"]
        )
    if data.get("storageType") is not None:
        out["storage_type"] = data["storageType"]
    if data.get("workflowVersionName") is not None:
        out["workflow_version_name"] = data["workflowVersionName"]
    if data.get("workflowName") is not None:
        out["workflow_name"] = data["workflowName"]
    return out
