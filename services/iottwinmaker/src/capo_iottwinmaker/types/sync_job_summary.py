"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#SyncJobSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iottwinmaker.types.id
    import capo_iottwinmaker.types.sync_job_status
    import capo_iottwinmaker.types.sync_source
    import capo_iottwinmaker.types.timestamp
    import capo_iottwinmaker.types.twin_maker_arn


class SyncJobSummary(TypedDict, closed=True):
    arn: NotRequired["capo_iottwinmaker.types.twin_maker_arn.TwinMakerArn"]
    """<p>The SyncJob summary ARN.</p>"""
    workspace_id: NotRequired["capo_iottwinmaker.types.id.Id"]
    """<p>The ID of the workspace that contains the sync job.</p>"""
    sync_source: NotRequired["capo_iottwinmaker.types.sync_source.SyncSource"]
    """<p>The sync source.</p>"""
    status: NotRequired["capo_iottwinmaker.types.sync_job_status.SyncJobStatus"]
    """<p>The SyncJob summaries status.</p>"""
    creation_date_time: NotRequired["capo_iottwinmaker.types.timestamp.Timestamp"]
    """<p>The creation date and time.</p>"""
    update_date_time: NotRequired["capo_iottwinmaker.types.timestamp.Timestamp"]
    """<p>The update date and time.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SyncJobSummary:
    out: SyncJobSummary = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("workspaceId") is not None:
        out["workspace_id"] = data["workspaceId"]
    if data.get("syncSource") is not None:
        out["sync_source"] = data["syncSource"]
    if data.get("status") is not None:
        import capo_iottwinmaker.types.sync_job_status

        out["status"] = capo_iottwinmaker.types.sync_job_status._deserialize_json(
            data["status"]
        )
    if data.get("creationDateTime") is not None:
        import capo_iottwinmaker.types.timestamp

        out["creation_date_time"] = capo_iottwinmaker.types.timestamp._deserialize_json(
            data["creationDateTime"]
        )
    if data.get("updateDateTime") is not None:
        import capo_iottwinmaker.types.timestamp

        out["update_date_time"] = capo_iottwinmaker.types.timestamp._deserialize_json(
            data["updateDateTime"]
        )
    return out
