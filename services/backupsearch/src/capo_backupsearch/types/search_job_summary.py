"""Generated from Smithy shape ``com.amazonaws.backupsearch#SearchJobSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_backupsearch.types.generic_id
    import capo_backupsearch.types.search_job_arn
    import capo_backupsearch.types.search_job_state
    import capo_backupsearch.types.search_scope_summary


class SearchJobSummary(TypedDict, closed=True):
    search_job_identifier: NotRequired["capo_backupsearch.types.generic_id.GenericId"]
    """<p>The unique string that specifies the search job.</p>"""
    search_job_arn: NotRequired["capo_backupsearch.types.search_job_arn.SearchJobArn"]
    """<p>The unique string that identifies the Amazon Resource Name (ARN) of the specified search job.</p>"""
    name: NotRequired["str"]
    """<p>This is the name of the search job.</p>"""
    status: NotRequired["capo_backupsearch.types.search_job_state.SearchJobState"]
    """<p>This is the status of the search job.</p>"""
    creation_time: NotRequired["datetime.datetime"]
    """<p>This is the creation time of the search job.</p>"""
    completion_time: NotRequired["datetime.datetime"]
    """<p>This is the completion time of the search job.</p>"""
    search_scope_summary: NotRequired[
        "capo_backupsearch.types.search_scope_summary.SearchScopeSummary"
    ]
    """<p>Returned summary of the specified search job scope, including: </p> <ul> <li> <p>TotalBackupsToScanCount, the number of recovery points returned by the search.</p> </li> <li> <p>TotalItemsToScanCount, the number of items returned by the search.</p> </li> </ul>"""
    status_message: NotRequired["str"]
    """<p>A status message will be returned for either a earch job with a status of <code>ERRORED</code> or a status of <code>COMPLETED</code> jobs with issues.</p> <p>For example, a message may say that a search contained recovery points unable to be scanned because of a permissions issue.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SearchJobSummary:
    out: SearchJobSummary = {}  # type: ignore[typeddict-item]
    if data.get("SearchJobIdentifier") is not None:
        out["search_job_identifier"] = data["SearchJobIdentifier"]
    if data.get("SearchJobArn") is not None:
        out["search_job_arn"] = data["SearchJobArn"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Status") is not None:
        import capo_backupsearch.types.search_job_state

        out["status"] = capo_backupsearch.types.search_job_state._deserialize_json(
            data["Status"]
        )
    if data.get("CreationTime") is not None:
        import capo_backupsearch.types._prelude.timestamp

        out["creation_time"] = (
            capo_backupsearch.types._prelude.timestamp._deserialize_json(
                data["CreationTime"]
            )
        )
    if data.get("CompletionTime") is not None:
        import capo_backupsearch.types._prelude.timestamp

        out["completion_time"] = (
            capo_backupsearch.types._prelude.timestamp._deserialize_json(
                data["CompletionTime"]
            )
        )
    if data.get("SearchScopeSummary") is not None:
        import capo_backupsearch.types.search_scope_summary

        out["search_scope_summary"] = (
            capo_backupsearch.types.search_scope_summary._deserialize_json(
                data["SearchScopeSummary"]
            )
        )
    if data.get("StatusMessage") is not None:
        out["status_message"] = data["StatusMessage"]
    return out
