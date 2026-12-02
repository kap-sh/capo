"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#GetCustomerAccountBulkJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.bulk_job_arn
    import capo_partnercentral_selling.types.bulk_job_status
    import capo_partnercentral_selling.types.date_time
    import capo_partnercentral_selling.types.file_name
    import capo_partnercentral_selling.types.job_id


class GetCustomerAccountBulkJobResponse(TypedDict, closed=True):
    arn: "capo_partnercentral_selling.types.bulk_job_arn.BulkJobArn"
    """<p>The Amazon Resource Name (ARN) of the bulk job.</p>"""
    id: "capo_partnercentral_selling.types.job_id.JobId"
    """<p>The unique identifier of the bulk job.</p>"""
    status: "capo_partnercentral_selling.types.bulk_job_status.BulkJobStatus"
    """<p>The current status of the bulk job.</p>"""
    file_name: NotRequired["capo_partnercentral_selling.types.file_name.FileName"]
    """<p>The name of the file that the job processes.</p>"""
    total_records: "int"
    """<p>The total number of records in the file. The value is 0 until the job reads the file.</p>"""
    processed_records: "int"
    """<p>The number of records that the job has finished processing.</p>"""
    success_count: "int"
    """<p>The number of records that the job processed successfully.</p>"""
    failure_count: "int"
    """<p>The number of records that failed.</p>"""
    deleted_count: "int"
    """<p>The number of accounts imported by this job that have since been deleted. This counter only increases, so the accounts still present equal <code>SuccessCount</code> minus <code>DeletedCount</code>.</p>"""
    failure_reason: NotRequired["str"]
    """<p>The reason that the job failed. Present only when the job status is <code>FAILED</code>.</p>"""
    created_at: "capo_partnercentral_selling.types.date_time.DateTime"
    """<p>The date and time when the bulk job was created.</p>"""
    completed_at: NotRequired["capo_partnercentral_selling.types.date_time.DateTime"]
    """<p>The date and time when the job finished. Absent while the job is running.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: GetCustomerAccountBulkJobResponse) -> dict:
    out: dict = {}
    out["Arn"] = value["arn"]
    out["Id"] = value["id"]
    import capo_partnercentral_selling.types.bulk_job_status

    out["Status"] = (
        capo_partnercentral_selling.types.bulk_job_status.serialize_aws_json_1_0(
            value["status"]
        )
    )
    if "file_name" in value:
        out["FileName"] = value["file_name"]
    out["TotalRecords"] = value["total_records"]
    out["ProcessedRecords"] = value["processed_records"]
    out["SuccessCount"] = value["success_count"]
    out["FailureCount"] = value["failure_count"]
    out["DeletedCount"] = value.get("deleted_count", 0)
    if "failure_reason" in value:
        out["FailureReason"] = value["failure_reason"]
    import capo_partnercentral_selling.types.date_time

    out["CreatedAt"] = (
        capo_partnercentral_selling.types.date_time.serialize_aws_json_1_0(
            value["created_at"]
        )
    )
    if "completed_at" in value:
        import capo_partnercentral_selling.types.date_time

        out["CompletedAt"] = (
            capo_partnercentral_selling.types.date_time.serialize_aws_json_1_0(
                value["completed_at"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> GetCustomerAccountBulkJobResponse:
    out: GetCustomerAccountBulkJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    else:
        out["arn"] = ""
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    else:
        out["id"] = ""
    if data.get("Status") is not None:
        import capo_partnercentral_selling.types.bulk_job_status

        out["status"] = (
            capo_partnercentral_selling.types.bulk_job_status.deserialize_aws_json_1_0(
                data["Status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_partnercentral_selling.types.bulk_job_status.BulkJobStatus", ""
        )
    if data.get("FileName") is not None:
        out["file_name"] = data["FileName"]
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
    if data.get("DeletedCount") is not None:
        out["deleted_count"] = data["DeletedCount"]
    else:
        out["deleted_count"] = 0
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
    if data.get("CreatedAt") is not None:
        import capo_partnercentral_selling.types.date_time

        out["created_at"] = (
            capo_partnercentral_selling.types.date_time.deserialize_aws_json_1_0(
                data["CreatedAt"]
            )
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("CompletedAt") is not None:
        import capo_partnercentral_selling.types.date_time

        out["completed_at"] = (
            capo_partnercentral_selling.types.date_time.deserialize_aws_json_1_0(
                data["CompletedAt"]
            )
        )
    return out
