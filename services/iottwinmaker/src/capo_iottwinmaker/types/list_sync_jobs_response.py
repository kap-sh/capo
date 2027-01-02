"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#ListSyncJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iottwinmaker.types.next_token
    import capo_iottwinmaker.types.sync_job_summaries


class ListSyncJobsResponse(TypedDict, closed=True):
    sync_job_summaries: NotRequired[
        "capo_iottwinmaker.types.sync_job_summaries.SyncJobSummaries"
    ]
    """<p>The listed SyncJob summaries.</p>"""
    next_token: NotRequired["capo_iottwinmaker.types.next_token.NextToken"]
    """<p>The string that specifies the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSyncJobsResponse:
    out: ListSyncJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("syncJobSummaries") is not None:
        import capo_iottwinmaker.types.sync_job_summaries

        out["sync_job_summaries"] = (
            capo_iottwinmaker.types.sync_job_summaries._deserialize_json(
                data["syncJobSummaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
