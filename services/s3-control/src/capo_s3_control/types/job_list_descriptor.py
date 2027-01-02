"""Generated from Smithy shape ``com.amazonaws.s3control#JobListDescriptor``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3_control._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3_control.types.job_creation_time
    import capo_s3_control.types.job_id
    import capo_s3_control.types.job_priority
    import capo_s3_control.types.job_progress_summary
    import capo_s3_control.types.job_status
    import capo_s3_control.types.job_termination_date
    import capo_s3_control.types.non_empty_max_length256_string
    import capo_s3_control.types.operation_name


class JobListDescriptor(TypedDict, closed=True):
    job_id: NotRequired["capo_s3_control.types.job_id.JobId"]
    """<p>The ID for the specified job.</p>"""
    description: NotRequired[
        "capo_s3_control.types.non_empty_max_length256_string.NonEmptyMaxLength256String"
    ]
    """<p>The user-specified description that was included in the specified job's <code>Create Job</code> request.</p>"""
    operation: NotRequired["capo_s3_control.types.operation_name.OperationName"]
    """<p>The operation that the specified job is configured to run on every object listed in the manifest.</p>"""
    priority: "capo_s3_control.types.job_priority.JobPriority"
    """<p>The current priority for the specified job.</p>"""
    status: NotRequired["capo_s3_control.types.job_status.JobStatus"]
    """<p>The specified job's current status.</p>"""
    creation_time: NotRequired[
        "capo_s3_control.types.job_creation_time.JobCreationTime"
    ]
    """<p>A timestamp indicating when the specified job was created.</p>"""
    termination_date: NotRequired[
        "capo_s3_control.types.job_termination_date.JobTerminationDate"
    ]
    """<p>A timestamp indicating when the specified job terminated. A job's termination date is the date and time when it succeeded, failed, or was canceled.</p>"""
    progress_summary: NotRequired[
        "capo_s3_control.types.job_progress_summary.JobProgressSummary"
    ]
    """<p>Describes the total number of tasks that the specified job has run, the number of tasks that succeeded, and the number of tasks that failed.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> JobListDescriptor:
    out: JobListDescriptor = {}  # type: ignore[typeddict-item]
    child_job_id = el.find("JobId")
    if child_job_id is not None:
        out["job_id"] = str(child_job_id.text or "")
    child_description = el.find("Description")
    if child_description is not None:
        out["description"] = str(child_description.text or "")
    child_operation = el.find("Operation")
    if child_operation is not None:
        import capo_s3_control.types.operation_name

        out["operation"] = capo_s3_control.types.operation_name._deserialize_xml(
            child_operation
        )
    child_priority = el.find("Priority")
    if child_priority is not None:
        out["priority"] = int(child_priority.text or "")
    else:
        out["priority"] = 0
    child_status = el.find("Status")
    if child_status is not None:
        import capo_s3_control.types.job_status

        out["status"] = capo_s3_control.types.job_status._deserialize_xml(child_status)
    child_creation_time = el.find("CreationTime")
    if child_creation_time is not None:
        import capo_s3_control.types.job_creation_time

        out["creation_time"] = capo_s3_control.types.job_creation_time._deserialize_xml(
            child_creation_time
        )
    child_termination_date = el.find("TerminationDate")
    if child_termination_date is not None:
        import capo_s3_control.types.job_termination_date

        out["termination_date"] = (
            capo_s3_control.types.job_termination_date._deserialize_xml(
                child_termination_date
            )
        )
    child_progress_summary = el.find("ProgressSummary")
    if child_progress_summary is not None:
        import capo_s3_control.types.job_progress_summary

        out["progress_summary"] = (
            capo_s3_control.types.job_progress_summary._deserialize_xml(
                child_progress_summary
            )
        )
    return out
