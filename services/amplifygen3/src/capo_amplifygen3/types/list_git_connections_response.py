"""Generated from Smithy shape ``com.amazonaws.amplifygen3#ListGitConnectionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.git_connection_list
    import capo_amplifygen3.types.next_token


class ListGitConnectionsResponse(TypedDict, closed=True):
    git_connections: "capo_amplifygen3.types.git_connection_list.GitConnectionList"
    """<p>The connected Git provider accounts.</p>"""
    next_token: NotRequired["capo_amplifygen3.types.next_token.NextToken"]
    """<p>The token to use in the next request to get the next page of results. This value is absent when there are no more results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListGitConnectionsResponse:
    out: ListGitConnectionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("GitConnections") is not None:
        import capo_amplifygen3.types.git_connection_list

        out["git_connections"] = (
            capo_amplifygen3.types.git_connection_list._deserialize_json(
                data["GitConnections"]
            )
        )
    else:
        out["git_connections"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
