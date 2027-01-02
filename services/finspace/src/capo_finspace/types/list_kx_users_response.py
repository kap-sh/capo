"""Generated from Smithy shape ``com.amazonaws.finspace#ListKxUsersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace.types.kx_user_list
    import capo_finspace.types.pagination_token


class ListKxUsersResponse(TypedDict, closed=True):
    users: NotRequired["capo_finspace.types.kx_user_list.KxUserList"]
    """<p>A list of users in a kdb environment.</p>"""
    next_token: NotRequired["capo_finspace.types.pagination_token.PaginationToken"]
    """<p>A token that indicates where a results page should begin.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListKxUsersResponse:
    out: ListKxUsersResponse = {}  # type: ignore[typeddict-item]
    if data.get("users") is not None:
        import capo_finspace.types.kx_user_list

        out["users"] = capo_finspace.types.kx_user_list._deserialize_json(data["users"])
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
