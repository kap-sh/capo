"""Generated from Smithy shape ``com.amazonaws.finspacedata#ListChangesetsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace_data.types.changeset_list
    import capo_finspace_data.types.pagination_token


class ListChangesetsResponse(TypedDict, closed=True):
    changesets: NotRequired["capo_finspace_data.types.changeset_list.ChangesetList"]
    """<p>List of Changesets found.</p>"""
    next_token: NotRequired["capo_finspace_data.types.pagination_token.PaginationToken"]
    """<p>A token that indicates where a results page should begin.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListChangesetsResponse:
    out: ListChangesetsResponse = {}  # type: ignore[typeddict-item]
    if data.get("changesets") is not None:
        import capo_finspace_data.types.changeset_list

        out["changesets"] = capo_finspace_data.types.changeset_list._deserialize_json(
            data["changesets"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
