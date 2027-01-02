"""Generated from Smithy shape ``com.amazonaws.finspacedata#ListDataViewsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace_data.types.data_view_list
    import capo_finspace_data.types.pagination_token


class ListDataViewsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_finspace_data.types.pagination_token.PaginationToken"]
    """<p>A token that indicates where a results page should begin.</p>"""
    data_views: NotRequired["capo_finspace_data.types.data_view_list.DataViewList"]
    """<p>A list of Dataviews.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDataViewsResponse:
    out: ListDataViewsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("dataViews") is not None:
        import capo_finspace_data.types.data_view_list

        out["data_views"] = capo_finspace_data.types.data_view_list._deserialize_json(
            data["dataViews"]
        )
    return out
