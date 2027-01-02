"""Generated from Smithy shape ``com.amazonaws.workmail#MailboxExportJob``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.description
    import capo_workmail.types.mailbox_export_job_id
    import capo_workmail.types.mailbox_export_job_state
    import capo_workmail.types.percentage
    import capo_workmail.types.s3_bucket_name
    import capo_workmail.types.s3_object_key
    import capo_workmail.types.timestamp
    import capo_workmail.types.work_mail_identifier


class MailboxExportJob(TypedDict, closed=True):
    job_id: NotRequired["capo_workmail.types.mailbox_export_job_id.MailboxExportJobId"]
    """<p>The identifier of the mailbox export job.</p>"""
    entity_id: NotRequired[
        "capo_workmail.types.work_mail_identifier.WorkMailIdentifier"
    ]
    """<p>The identifier of the user or resource associated with the mailbox.</p>"""
    description: NotRequired["capo_workmail.types.description.Description"]
    """<p>The mailbox export job description.</p>"""
    s3_bucket_name: NotRequired["capo_workmail.types.s3_bucket_name.S3BucketName"]
    """<p>The name of the S3 bucket.</p>"""
    s3_path: NotRequired["capo_workmail.types.s3_object_key.S3ObjectKey"]
    """<p>The path to the S3 bucket and file that the mailbox export job exports to.</p>"""
    estimated_progress: "capo_workmail.types.percentage.Percentage"
    """<p>The estimated progress of the mailbox export job, in percentage points.</p>"""
    state: NotRequired[
        "capo_workmail.types.mailbox_export_job_state.MailboxExportJobState"
    ]
    """<p>The state of the mailbox export job.</p>"""
    start_time: NotRequired["capo_workmail.types.timestamp.Timestamp"]
    """<p>The mailbox export job start timestamp.</p>"""
    end_time: NotRequired["capo_workmail.types.timestamp.Timestamp"]
    """<p>The mailbox export job end timestamp.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MailboxExportJob:
    out: MailboxExportJob = {}  # type: ignore[typeddict-item]
    if data.get("JobId") is not None:
        out["job_id"] = data["JobId"]
    if data.get("EntityId") is not None:
        out["entity_id"] = data["EntityId"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("S3BucketName") is not None:
        out["s3_bucket_name"] = data["S3BucketName"]
    if data.get("S3Path") is not None:
        out["s3_path"] = data["S3Path"]
    if data.get("EstimatedProgress") is not None:
        out["estimated_progress"] = data["EstimatedProgress"]
    else:
        out["estimated_progress"] = 0
    if data.get("State") is not None:
        import capo_workmail.types.mailbox_export_job_state

        out["state"] = (
            capo_workmail.types.mailbox_export_job_state._deserialize_aws_json_1_1(
                data["State"]
            )
        )
    if data.get("StartTime") is not None:
        import capo_workmail.types.timestamp

        out["start_time"] = capo_workmail.types.timestamp._deserialize_aws_json_1_1(
            data["StartTime"]
        )
    if data.get("EndTime") is not None:
        import capo_workmail.types.timestamp

        out["end_time"] = capo_workmail.types.timestamp._deserialize_aws_json_1_1(
            data["EndTime"]
        )
    return out
