"""Generated from Smithy shape ``com.amazonaws.backup#RestoreJobSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.account_id
    import capo_backup.types.integer
    import capo_backup.types.region
    import capo_backup.types.resource_type
    import capo_backup.types.restore_job_state
    import capo_backup.types.timestamp


class RestoreJobSummary(TypedDict, closed=True):
    region: NotRequired["capo_backup.types.region.Region"]
    """<p>The Amazon Web Services Regions within the job summary.</p>"""
    account_id: NotRequired["capo_backup.types.account_id.AccountId"]
    """<p>The account ID that owns the jobs within the summary.</p>"""
    state: NotRequired["capo_backup.types.restore_job_state.RestoreJobState"]
    """<p>This value is job count for jobs with the specified state.</p>"""
    resource_type: NotRequired["capo_backup.types.resource_type.ResourceType"]
    """<p>This value is the job count for the specified resource type. The request <code>GetSupportedResourceTypes</code> returns strings for supported resource types.</p>"""
    count: "capo_backup.types.integer.integer"
    """<p>The value as a number of jobs in a job summary.</p>"""
    start_time: NotRequired["capo_backup.types.timestamp.timestamp"]
    """<p>The value of time in number format of a job start time.</p> <p>This value is the time in Unix format, Coordinated Universal Time (UTC), and accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM.</p>"""
    end_time: NotRequired["capo_backup.types.timestamp.timestamp"]
    """<p>The value of time in number format of a job end time.</p> <p>This value is the time in Unix format, Coordinated Universal Time (UTC), and accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RestoreJobSummary:
    out: RestoreJobSummary = {}  # type: ignore[typeddict-item]
    if data.get("Region") is not None:
        out["region"] = data["Region"]
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    if data.get("State") is not None:
        import capo_backup.types.restore_job_state

        out["state"] = capo_backup.types.restore_job_state._deserialize_json(
            data["State"]
        )
    if data.get("ResourceType") is not None:
        out["resource_type"] = data["ResourceType"]
    if data.get("Count") is not None:
        out["count"] = data["Count"]
    else:
        out["count"] = 0
    if data.get("StartTime") is not None:
        import capo_backup.types.timestamp

        out["start_time"] = capo_backup.types.timestamp._deserialize_json(
            data["StartTime"]
        )
    if data.get("EndTime") is not None:
        import capo_backup.types.timestamp

        out["end_time"] = capo_backup.types.timestamp._deserialize_json(data["EndTime"])
    return out
