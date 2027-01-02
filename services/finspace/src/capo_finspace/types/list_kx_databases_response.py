"""Generated from Smithy shape ``com.amazonaws.finspace#ListKxDatabasesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace.types.kx_databases
    import capo_finspace.types.pagination_token


class ListKxDatabasesResponse(TypedDict, closed=True):
    kx_databases: NotRequired["capo_finspace.types.kx_databases.KxDatabases"]
    """<p>A list of databases in the kdb environment.</p>"""
    next_token: NotRequired["capo_finspace.types.pagination_token.PaginationToken"]
    """<p>A token that indicates where a results page should begin.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListKxDatabasesResponse:
    out: ListKxDatabasesResponse = {}  # type: ignore[typeddict-item]
    if data.get("kxDatabases") is not None:
        import capo_finspace.types.kx_databases

        out["kx_databases"] = capo_finspace.types.kx_databases._deserialize_json(
            data["kxDatabases"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
