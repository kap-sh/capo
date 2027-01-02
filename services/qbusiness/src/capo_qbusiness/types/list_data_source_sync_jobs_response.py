"""Generated from Smithy shape ``com.amazonaws.qbusiness#ListDataSourceSyncJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.data_source_sync_jobs
    import capo_qbusiness.types.next_token


class ListDataSourceSyncJobsResponse(TypedDict, closed=True):
    history: NotRequired[
        "capo_qbusiness.types.data_source_sync_jobs.DataSourceSyncJobs"
    ]
    """<p>A history of synchronization jobs for the data source connector.</p>"""
    next_token: NotRequired["capo_qbusiness.types.next_token.NextToken"]
    """<p>If the response is truncated, Amazon Q Business returns this token. You can use this token in any subsequent request to retrieve the next set of jobs.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDataSourceSyncJobsResponse:
    out: ListDataSourceSyncJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("history") is not None:
        import capo_qbusiness.types.data_source_sync_jobs

        out["history"] = capo_qbusiness.types.data_source_sync_jobs._deserialize_json(
            data["history"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
