"""Generated from Smithy shape ``com.amazonaws.omics#ListRunsInBatchResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.list_token
    import capo_omics.types.run_batch_list


class ListRunsInBatchResponse(TypedDict, closed=True):
    runs: NotRequired["capo_omics.types.run_batch_list.RunBatchList"]
    """<p>A list of run entries in the batch. See <code>RunBatchListItem</code>.</p>"""
    next_token: NotRequired["capo_omics.types.list_token.ListToken"]
    """<p>A pagination token to retrieve the next page of results. Absent when the last run has been returned.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListRunsInBatchResponse:
    out: ListRunsInBatchResponse = {}  # type: ignore[typeddict-item]
    if data.get("runs") is not None:
        import capo_omics.types.run_batch_list

        out["runs"] = capo_omics.types.run_batch_list._deserialize_json(data["runs"])
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
