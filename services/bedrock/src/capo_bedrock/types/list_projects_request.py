"""Generated from Smithy shape ``com.amazonaws.bedrock#ListProjectsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.pagination_token
    import capo_bedrock.types.project_max_results
    import capo_bedrock.types.project_status


class ListProjectsRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_bedrock.types.pagination_token.PaginationToken"]
    """<p>Continuation token from a previous ListProjects response.</p>"""
    max_results: NotRequired["capo_bedrock.types.project_max_results.ProjectMaxResults"]
    """<p>The maximum number of projects to return in one response, from 1 to 100. The default is 20.</p>"""
    status_filter: NotRequired["capo_bedrock.types.project_status.ProjectStatus"]
    """<p>Returns only the projects in this lifecycle status. When absent, no status filtering is applied and every project is returned. New lifecycle states extend the <code>ProjectStatus</code> enum, and with it this filter, compatibly.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListProjectsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListProjectsRequest:
    out: ListProjectsRequest = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("statusFilter") is not None:
        import capo_bedrock.types.project_status

        out["status_filter"] = capo_bedrock.types.project_status.deserialize_json(
            data["statusFilter"]
        )
    return out
