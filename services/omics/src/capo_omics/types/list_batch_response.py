"""Generated from Smithy shape ``com.amazonaws.omics#ListBatchResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.batch_list
    import capo_omics.types.list_token


class ListBatchResponse(TypedDict, closed=True):
    items: NotRequired["capo_omics.types.batch_list.BatchList"]
    """<p>A list of batch summary objects. See <code>BatchListItem</code>.</p>"""
    next_token: NotRequired["capo_omics.types.list_token.ListToken"]
    """<p>A pagination token to retrieve the next page of results. Absent when no further results are available.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListBatchResponse:
    out: ListBatchResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_omics.types.batch_list

        out["items"] = capo_omics.types.batch_list._deserialize_json(data["items"])
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
