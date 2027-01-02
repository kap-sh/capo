"""Generated from Smithy shape ``com.amazonaws.backup#ListBackupJobSummariesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.backup_job_summary_list
    import capo_backup.types.string


class ListBackupJobSummariesOutput(TypedDict, closed=True):
    backup_job_summaries: NotRequired[
        "capo_backup.types.backup_job_summary_list.BackupJobSummaryList"
    ]
    """<p>The summary information.</p>"""
    aggregation_period: NotRequired["capo_backup.types.string.string"]
    """<p>The period for the returned results.</p> <ul> <li> <p> <code>ONE_DAY</code> - The daily job count for the prior 14 days.</p> </li> <li> <p> <code>SEVEN_DAYS</code> - The aggregated job count for the prior 7 days.</p> </li> <li> <p> <code>FOURTEEN_DAYS</code> - The aggregated job count for prior 14 days.</p> </li> </ul>"""
    next_token: NotRequired["capo_backup.types.string.string"]
    """<p>The next item following a partial list of returned resources. For example, if a request is made to return <code>MaxResults</code> number of resources, <code>NextToken</code> allows you to return more items in your list starting at the location pointed to by the next token.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListBackupJobSummariesOutput:
    out: ListBackupJobSummariesOutput = {}  # type: ignore[typeddict-item]
    if data.get("BackupJobSummaries") is not None:
        import capo_backup.types.backup_job_summary_list

        out["backup_job_summaries"] = (
            capo_backup.types.backup_job_summary_list._deserialize_json(
                data["BackupJobSummaries"]
            )
        )
    if data.get("AggregationPeriod") is not None:
        out["aggregation_period"] = data["AggregationPeriod"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
