"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#OpportunityBulkJobSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.bulk_file_name
    import capo_partnercentral_selling.types.bulk_job_id
    import capo_partnercentral_selling.types.bulk_job_status
    import capo_partnercentral_selling.types.bulk_operation_type
    import capo_partnercentral_selling.types.date_time


class OpportunityBulkJobSummary(TypedDict, closed=True):
    job_id: "capo_partnercentral_selling.types.bulk_job_id.BulkJobId"
    """<p>The unique identifier of the bulk job.</p>"""
    status: "capo_partnercentral_selling.types.bulk_job_status.BulkJobStatus"
    """<p>The current status of the bulk job.</p>"""
    total_records: "int"
    """<p>The total number of records in the input file.</p>"""
    processed_records: "int"
    """<p>The number of records that Partner Central has processed so far.</p>"""
    success_count: "int"
    """<p>The number of records that succeeded.</p>"""
    failure_count: "int"
    """<p>The number of records that failed.</p>"""
    created_at: "capo_partnercentral_selling.types.date_time.DateTime"
    """<p>The date and time, in UTC, when you created the bulk job.</p>"""
    started_at: NotRequired["capo_partnercentral_selling.types.date_time.DateTime"]
    """<p>The date and time, in UTC, when the bulk job started processing records.</p>"""
    completed_at: NotRequired["capo_partnercentral_selling.types.date_time.DateTime"]
    """<p>The date and time, in UTC, when the bulk job finished.</p>"""
    failure_reason: NotRequired["str"]
    """<p>The reason that the bulk job failed. Present only when <code>Status</code> is <code>FAILED</code>.</p>"""
    file_name: NotRequired[
        "capo_partnercentral_selling.types.bulk_file_name.BulkFileName"
    ]
    """<p>The name of the input file that started the bulk job. Use it to identify the job by its file.</p>"""
    operation_type: NotRequired[
        "capo_partnercentral_selling.types.bulk_operation_type.BulkOperationType"
    ]
    """<p>Indicates whether the bulk job creates or updates opportunities, based on the template of the input file. Partner Central doesn't set this field until it reads the file.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> OpportunityBulkJobSummary:
    out: OpportunityBulkJobSummary = {}  # type: ignore[typeddict-item]
    if data.get("JobId") is not None:
        out["job_id"] = data["JobId"]
    else:
        out["job_id"] = ""
    if data.get("Status") is not None:
        import capo_partnercentral_selling.types.bulk_job_status

        out["status"] = (
            capo_partnercentral_selling.types.bulk_job_status._deserialize_aws_json_1_0(
                data["Status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_partnercentral_selling.types.bulk_job_status.BulkJobStatus", ""
        )
    if data.get("TotalRecords") is not None:
        out["total_records"] = data["TotalRecords"]
    else:
        out["total_records"] = 0
    if data.get("ProcessedRecords") is not None:
        out["processed_records"] = data["ProcessedRecords"]
    else:
        out["processed_records"] = 0
    if data.get("SuccessCount") is not None:
        out["success_count"] = data["SuccessCount"]
    else:
        out["success_count"] = 0
    if data.get("FailureCount") is not None:
        out["failure_count"] = data["FailureCount"]
    else:
        out["failure_count"] = 0
    if data.get("CreatedAt") is not None:
        import capo_partnercentral_selling.types.date_time

        out["created_at"] = (
            capo_partnercentral_selling.types.date_time._deserialize_aws_json_1_0(
                data["CreatedAt"]
            )
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("StartedAt") is not None:
        import capo_partnercentral_selling.types.date_time

        out["started_at"] = (
            capo_partnercentral_selling.types.date_time._deserialize_aws_json_1_0(
                data["StartedAt"]
            )
        )
    if data.get("CompletedAt") is not None:
        import capo_partnercentral_selling.types.date_time

        out["completed_at"] = (
            capo_partnercentral_selling.types.date_time._deserialize_aws_json_1_0(
                data["CompletedAt"]
            )
        )
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
    if data.get("FileName") is not None:
        out["file_name"] = data["FileName"]
    if data.get("OperationType") is not None:
        import capo_partnercentral_selling.types.bulk_operation_type

        out["operation_type"] = (
            capo_partnercentral_selling.types.bulk_operation_type._deserialize_aws_json_1_0(
                data["OperationType"]
            )
        )
    return out
