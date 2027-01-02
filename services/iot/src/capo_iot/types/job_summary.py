"""Generated from Smithy shape ``com.amazonaws.iot#JobSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.boolean_wrapper_object
    import capo_iot.types.date_type
    import capo_iot.types.job_arn
    import capo_iot.types.job_id
    import capo_iot.types.job_status
    import capo_iot.types.target_selection
    import capo_iot.types.thing_group_id


class JobSummary(TypedDict, closed=True):
    job_arn: NotRequired["capo_iot.types.job_arn.JobArn"]
    """<p>The job ARN.</p>"""
    job_id: NotRequired["capo_iot.types.job_id.JobId"]
    """<p>The unique identifier you assigned to this job when it was created.</p>"""
    thing_group_id: NotRequired["capo_iot.types.thing_group_id.ThingGroupId"]
    """<p>The ID of the thing group.</p>"""
    target_selection: NotRequired["capo_iot.types.target_selection.TargetSelection"]
    """<p>Specifies whether the job will continue to run (CONTINUOUS), or will be complete after all those things specified as targets have completed the job (SNAPSHOT). If continuous, the job may also be run on a thing when a change is detected in a target. For example, a job will run on a thing when the thing is added to a target group, even after the job was completed by all things originally in the group.</p> <note> <p>We recommend that you use continuous jobs instead of snapshot jobs for dynamic thing group targets. By using continuous jobs, devices that join the group receive the job execution even after the job has been created.</p> </note>"""
    status: NotRequired["capo_iot.types.job_status.JobStatus"]
    """<p>The job summary status.</p>"""
    created_at: NotRequired["capo_iot.types.date_type.DateType"]
    """<p>The time, in seconds since the epoch, when the job was created.</p>"""
    last_updated_at: NotRequired["capo_iot.types.date_type.DateType"]
    """<p>The time, in seconds since the epoch, when the job was last updated.</p>"""
    completed_at: NotRequired["capo_iot.types.date_type.DateType"]
    """<p>The time, in seconds since the epoch, when the job completed.</p>"""
    is_concurrent: NotRequired[
        "capo_iot.types.boolean_wrapper_object.BooleanWrapperObject"
    ]
    """<p>Indicates whether a job is concurrent. Will be true when a job is rolling out new job executions or canceling previously created executions, otherwise false.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> JobSummary:
    out: JobSummary = {}  # type: ignore[typeddict-item]
    if data.get("jobArn") is not None:
        out["job_arn"] = data["jobArn"]
    if data.get("jobId") is not None:
        out["job_id"] = data["jobId"]
    if data.get("thingGroupId") is not None:
        out["thing_group_id"] = data["thingGroupId"]
    if data.get("targetSelection") is not None:
        import capo_iot.types.target_selection

        out["target_selection"] = capo_iot.types.target_selection._deserialize_json(
            data["targetSelection"]
        )
    if data.get("status") is not None:
        import capo_iot.types.job_status

        out["status"] = capo_iot.types.job_status._deserialize_json(data["status"])
    if data.get("createdAt") is not None:
        import capo_iot.types.date_type

        out["created_at"] = capo_iot.types.date_type._deserialize_json(
            data["createdAt"]
        )
    if data.get("lastUpdatedAt") is not None:
        import capo_iot.types.date_type

        out["last_updated_at"] = capo_iot.types.date_type._deserialize_json(
            data["lastUpdatedAt"]
        )
    if data.get("completedAt") is not None:
        import capo_iot.types.date_type

        out["completed_at"] = capo_iot.types.date_type._deserialize_json(
            data["completedAt"]
        )
    if data.get("isConcurrent") is not None:
        out["is_concurrent"] = data["isConcurrent"]
    return out
