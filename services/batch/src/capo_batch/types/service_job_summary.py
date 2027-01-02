"""Generated from Smithy shape ``com.amazonaws.batch#ServiceJobSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.boolean
    import capo_batch.types.latest_service_job_attempt
    import capo_batch.types.long
    import capo_batch.types.service_job_capacity_usage_summary_list
    import capo_batch.types.service_job_status
    import capo_batch.types.service_job_type
    import capo_batch.types.string


class ServiceJobSummary(TypedDict, closed=True):
    latest_attempt: NotRequired[
        "capo_batch.types.latest_service_job_attempt.LatestServiceJobAttempt"
    ]
    """<p>Information about the latest attempt for the service job.</p>"""
    capacity_usage: NotRequired[
        "capo_batch.types.service_job_capacity_usage_summary_list.ServiceJobCapacityUsageSummaryList"
    ]
    """<p>The capacity usage information for this service job, including the unit of measure and quantity of resources being used.</p>"""
    created_at: NotRequired["capo_batch.types.long.Long"]
    """<p>The Unix timestamp (in milliseconds) for when the service job was created.</p>"""
    job_arn: NotRequired["capo_batch.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the service job.</p>"""
    job_id: NotRequired["capo_batch.types.string.String"]
    """<p>The job ID for the service job.</p>"""
    job_name: NotRequired["capo_batch.types.string.String"]
    """<p>The name of the service job.</p>"""
    scheduled_at: NotRequired["capo_batch.types.long.Long"]
    """<p>The Unix timestamp (in milliseconds) for when the service job was scheduled for execution.</p>"""
    service_job_type: NotRequired["capo_batch.types.service_job_type.ServiceJobType"]
    """<p>The type of service job. For SageMaker Training jobs, this value is <code>SAGEMAKER_TRAINING</code>.</p>"""
    share_identifier: NotRequired["capo_batch.types.string.String"]
    """<p>The share identifier for the job.</p>"""
    quota_share_name: NotRequired["capo_batch.types.string.String"]
    """<p>The quota share for the service job.</p>"""
    status: NotRequired["capo_batch.types.service_job_status.ServiceJobStatus"]
    """<p>The current status of the service job. </p>"""
    status_reason: NotRequired["capo_batch.types.string.String"]
    """<p>A short string to provide more details on the current status of the service job.</p>"""
    started_at: NotRequired["capo_batch.types.long.Long"]
    """<p>The Unix timestamp (in milliseconds) for when the service job was started.</p>"""
    stopped_at: NotRequired["capo_batch.types.long.Long"]
    """<p>The Unix timestamp (in milliseconds) for when the service job stopped running.</p>"""
    is_terminated: NotRequired["capo_batch.types.boolean.Boolean"]
    """<p>Indicates whether a termination request has been accepted for the service job. This field is only present when the value is <code>true</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ServiceJobSummary:
    out: ServiceJobSummary = {}  # type: ignore[typeddict-item]
    if data.get("latestAttempt") is not None:
        import capo_batch.types.latest_service_job_attempt

        out["latest_attempt"] = (
            capo_batch.types.latest_service_job_attempt._deserialize_json(
                data["latestAttempt"]
            )
        )
    if data.get("capacityUsage") is not None:
        import capo_batch.types.service_job_capacity_usage_summary_list

        out["capacity_usage"] = (
            capo_batch.types.service_job_capacity_usage_summary_list._deserialize_json(
                data["capacityUsage"]
            )
        )
    if data.get("createdAt") is not None:
        out["created_at"] = data["createdAt"]
    if data.get("jobArn") is not None:
        out["job_arn"] = data["jobArn"]
    if data.get("jobId") is not None:
        out["job_id"] = data["jobId"]
    if data.get("jobName") is not None:
        out["job_name"] = data["jobName"]
    if data.get("scheduledAt") is not None:
        out["scheduled_at"] = data["scheduledAt"]
    if data.get("serviceJobType") is not None:
        import capo_batch.types.service_job_type

        out["service_job_type"] = capo_batch.types.service_job_type._deserialize_json(
            data["serviceJobType"]
        )
    if data.get("shareIdentifier") is not None:
        out["share_identifier"] = data["shareIdentifier"]
    if data.get("quotaShareName") is not None:
        out["quota_share_name"] = data["quotaShareName"]
    if data.get("status") is not None:
        import capo_batch.types.service_job_status

        out["status"] = capo_batch.types.service_job_status._deserialize_json(
            data["status"]
        )
    if data.get("statusReason") is not None:
        out["status_reason"] = data["statusReason"]
    if data.get("startedAt") is not None:
        out["started_at"] = data["startedAt"]
    if data.get("stoppedAt") is not None:
        out["stopped_at"] = data["stoppedAt"]
    if data.get("isTerminated") is not None:
        out["is_terminated"] = data["isTerminated"]
    return out
