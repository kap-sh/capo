"""Generated from Smithy shape ``com.amazonaws.cleanrooms#ListCollaborationChangeRequestsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cleanrooms.types.change_request_status
    import capo_cleanrooms.types.collaboration_identifier
    import capo_cleanrooms.types.max_results
    import capo_cleanrooms.types.pagination_token


class ListCollaborationChangeRequestsInput(TypedDict, closed=True):
    collaboration_identifier: (
        "capo_cleanrooms.types.collaboration_identifier.CollaborationIdentifier"
    )
    """<p>The identifier of the collaboration that the change request is made against.</p>"""
    status: NotRequired[
        "capo_cleanrooms.types.change_request_status.ChangeRequestStatus"
    ]
    """<p>A filter to only return change requests with the specified status.</p>"""
    next_token: NotRequired["capo_cleanrooms.types.pagination_token.PaginationToken"]
    """<p>The pagination token that's used to fetch the next set of results.</p>"""
    max_results: NotRequired["capo_cleanrooms.types.max_results.MaxResults"]
    """<p>The maximum number of results that are returned for an API request call.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListCollaborationChangeRequestsInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListCollaborationChangeRequestsInput:
    out: ListCollaborationChangeRequestsInput = {}  # type: ignore[typeddict-item]
    if data.get("collaborationIdentifier") is not None:
        out["collaboration_identifier"] = data["collaborationIdentifier"]
    else:
        out["collaboration_identifier"] = ""
    if data.get("status") is not None:
        import capo_cleanrooms.types.change_request_status

        out["status"] = capo_cleanrooms.types.change_request_status.deserialize_json(
            data["status"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    return out
