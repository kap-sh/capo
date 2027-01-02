"""Generated from Smithy shape ``com.amazonaws.omics#ListRunCachesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.list_token
    import capo_omics.types.run_cache_list


class ListRunCachesResponse(TypedDict, closed=True):
    items: NotRequired["capo_omics.types.run_cache_list.RunCacheList"]
    """<p>Details about each run cache in the response.</p>"""
    next_token: NotRequired["capo_omics.types.list_token.ListToken"]
    """<p>Pagination token to retrieve additional run caches. If the response does not have a <code>nextToken</code>value, you have reached to the end of the list.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListRunCachesResponse:
    out: ListRunCachesResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_omics.types.run_cache_list

        out["items"] = capo_omics.types.run_cache_list._deserialize_json(data["items"])
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
