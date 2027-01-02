"""Generated from Smithy shape ``com.amazonaws.backup#ReportJob``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.arn
    import capo_backup.types.report_destination
    import capo_backup.types.report_job_id
    import capo_backup.types.string
    import capo_backup.types.timestamp


class ReportJob(TypedDict, closed=True):
    report_job_id: NotRequired["capo_backup.types.report_job_id.ReportJobId"]
    """<p>The identifier for a report job. A unique, randomly generated, Unicode, UTF-8 encoded string that is at most 1,024 bytes long. Report job IDs cannot be edited.</p>"""
    report_plan_arn: NotRequired["capo_backup.types.arn.ARN"]
    """<p>An Amazon Resource Name (ARN) that uniquely identifies a resource. The format of the ARN depends on the resource type.</p>"""
    report_template: NotRequired["capo_backup.types.string.string"]
    """<p>Identifies the report template for the report. Reports are built using a report template. The report templates are: </p> <p> <code>RESOURCE_COMPLIANCE_REPORT | CONTROL_COMPLIANCE_REPORT | BACKUP_JOB_REPORT | COPY_JOB_REPORT | RESTORE_JOB_REPORT</code> </p>"""
    creation_time: NotRequired["capo_backup.types.timestamp.timestamp"]
    """<p>The date and time that a report job is created, in Unix format and Coordinated Universal Time (UTC). The value of <code>CreationTime</code> is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM.</p>"""
    completion_time: NotRequired["capo_backup.types.timestamp.timestamp"]
    """<p>The date and time that a report job is completed, in Unix format and Coordinated Universal Time (UTC). The value of <code>CompletionTime</code> is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM.</p>"""
    status: NotRequired["capo_backup.types.string.string"]
    """<p>The status of a report job. The statuses are:</p> <p> <code>CREATED | RUNNING | COMPLETED | FAILED</code> </p> <p> <code>COMPLETED</code> means that the report is available for your review at your designated destination. If the status is <code>FAILED</code>, review the <code>StatusMessage</code> for the reason.</p>"""
    status_message: NotRequired["capo_backup.types.string.string"]
    """<p>A message explaining the status of the report job.</p>"""
    report_destination: NotRequired[
        "capo_backup.types.report_destination.ReportDestination"
    ]
    """<p>The S3 bucket name and S3 keys for the destination where the report job publishes the report.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ReportJob:
    out: ReportJob = {}  # type: ignore[typeddict-item]
    if data.get("ReportJobId") is not None:
        out["report_job_id"] = data["ReportJobId"]
    if data.get("ReportPlanArn") is not None:
        out["report_plan_arn"] = data["ReportPlanArn"]
    if data.get("ReportTemplate") is not None:
        out["report_template"] = data["ReportTemplate"]
    if data.get("CreationTime") is not None:
        import capo_backup.types.timestamp

        out["creation_time"] = capo_backup.types.timestamp._deserialize_json(
            data["CreationTime"]
        )
    if data.get("CompletionTime") is not None:
        import capo_backup.types.timestamp

        out["completion_time"] = capo_backup.types.timestamp._deserialize_json(
            data["CompletionTime"]
        )
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    if data.get("StatusMessage") is not None:
        out["status_message"] = data["StatusMessage"]
    if data.get("ReportDestination") is not None:
        import capo_backup.types.report_destination

        out["report_destination"] = (
            capo_backup.types.report_destination._deserialize_json(
                data["ReportDestination"]
            )
        )
    return out
