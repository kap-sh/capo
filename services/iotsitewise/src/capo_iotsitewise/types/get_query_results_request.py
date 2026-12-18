"""Generated from Smithy shape ``com.amazonaws.iotsitewise#GetQueryResultsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.query_id
    import capo_iotsitewise.types.query_max_results
    import capo_iotsitewise.types.query_next_token
    import capo_iotsitewise.types.workspace_name


class GetQueryResultsRequest(TypedDict, closed=True):
    workspace_name: "capo_iotsitewise.types.workspace_name.WorkspaceName"
    """<p>The name of the workspace associated with the query.</p>"""
    query_id: "capo_iotsitewise.types.query_id.QueryId"
    """<p>The unique identifier for the query execution.</p>"""
    max_results: NotRequired["capo_iotsitewise.types.query_max_results.QueryMaxResults"]
    """<p>The maximum number of results to return for each paginated request.</p>"""
    next_token: NotRequired["capo_iotsitewise.types.query_next_token.QueryNextToken"]
    """<p>The token to be used for the next set of paginated results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetQueryResultsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetQueryResultsRequest:
    out: GetQueryResultsRequest = {}  # type: ignore[typeddict-item]
    if data.get("workspaceName") is not None:
        out["workspace_name"] = data["workspaceName"]
    else:
        out["workspace_name"] = ""
    if data.get("queryId") is not None:
        out["query_id"] = data["queryId"]
    else:
        out["query_id"] = ""
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
