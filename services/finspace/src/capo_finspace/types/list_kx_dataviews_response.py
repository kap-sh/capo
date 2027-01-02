"""Generated from Smithy shape ``com.amazonaws.finspace#ListKxDataviewsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace.types.kx_dataviews
    import capo_finspace.types.pagination_token


class ListKxDataviewsResponse(TypedDict, closed=True):
    kx_dataviews: NotRequired["capo_finspace.types.kx_dataviews.KxDataviews"]
    """<p> The list of kdb dataviews that are currently active for the given database. </p>"""
    next_token: NotRequired["capo_finspace.types.pagination_token.PaginationToken"]
    """<p> A token that indicates where a results page should begin. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListKxDataviewsResponse:
    out: ListKxDataviewsResponse = {}  # type: ignore[typeddict-item]
    if data.get("kxDataviews") is not None:
        import capo_finspace.types.kx_dataviews

        out["kx_dataviews"] = capo_finspace.types.kx_dataviews._deserialize_json(
            data["kxDataviews"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
