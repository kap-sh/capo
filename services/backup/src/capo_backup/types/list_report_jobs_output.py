"""Generated from Smithy shape ``com.amazonaws.backup#ListReportJobsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.report_job_list
    import capo_backup.types.string


class ListReportJobsOutput(TypedDict, closed=True):
    report_jobs: NotRequired["capo_backup.types.report_job_list.ReportJobList"]
    """<p>Details about your report jobs in JSON format.</p>"""
    next_token: NotRequired["capo_backup.types.string.string"]
    """<p>An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListReportJobsOutput:
    out: ListReportJobsOutput = {}  # type: ignore[typeddict-item]
    if data.get("ReportJobs") is not None:
        import capo_backup.types.report_job_list

        out["report_jobs"] = capo_backup.types.report_job_list._deserialize_json(
            data["ReportJobs"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
