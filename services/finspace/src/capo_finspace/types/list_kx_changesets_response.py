"""Generated from Smithy shape ``com.amazonaws.finspace#ListKxChangesetsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace.types.kx_changesets
    import capo_finspace.types.pagination_token


class ListKxChangesetsResponse(TypedDict, closed=True):
    kx_changesets: NotRequired["capo_finspace.types.kx_changesets.KxChangesets"]
    """<p>A list of changesets for a database.</p>"""
    next_token: NotRequired["capo_finspace.types.pagination_token.PaginationToken"]
    """<p>A token that indicates where a results page should begin.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListKxChangesetsResponse:
    out: ListKxChangesetsResponse = {}  # type: ignore[typeddict-item]
    if data.get("kxChangesets") is not None:
        import capo_finspace.types.kx_changesets

        out["kx_changesets"] = capo_finspace.types.kx_changesets._deserialize_json(
            data["kxChangesets"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
