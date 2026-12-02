"""Generated from Smithy shape ``com.amazonaws.context#ListChangeSetOperationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.agent_context_identifier
    import capo_context.types.change_set_id
    import capo_context.types.max_results
    import capo_context.types.pagination_token


class ListChangeSetOperationsRequest(TypedDict, closed=True):
    change_set_id: "capo_context.types.change_set_id.ChangeSetId"
    """<p>The change set whose operations to page through, by its opaque instance ID.</p>"""
    agent_context_id: (
        "capo_context.types.agent_context_identifier.AgentContextIdentifier"
    )
    """<p>The agent context that owns the change set, as an ID or ARN. Authorization is on this agent context's ARN, and a change set of another agent context is a ResourceNotFoundException.</p>"""
    max_results: NotRequired["capo_context.types.max_results.MaxResults"]
    """<p>Maximum number of operations per page (upper bound, not a target). Defaults to 50. A value outside 1–100 fails with <code>ValidationException</code>.</p>"""
    next_token: NotRequired["capo_context.types.pagination_token.PaginationToken"]
    """<p>The pagination token from a previous response. Omit it for the first page.</p> <p>The request fails with <code>ValidationException</code>, and you must start again without a token, in these cases:</p> <ul> <li> <p>The token was issued before an <code>UpdateChangeSet</code> edit, and the change set is still <code>PENDING</code>.</p> </li> <li> <p>The token was issued while an edited change set was <code>PENDING</code>, and the change set's status has since changed.</p> </li> <li> <p>The token was issued to another end user or for another change set.</p> </li> </ul> <p>On an <code>ACL_RESTRICTED</code> change set, AWS Context checks access before it reads the token, so a caller without access gets <code>AccessDeniedException</code> whatever token it sends. For an allowed end user, the token also carries the access decision, which expires after a few minutes. AWS Context then checks access again before it returns the page.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListChangeSetOperationsRequest) -> dict:
    out: dict = {}
    out["changeSetId"] = value["change_set_id"]
    out["agentContextId"] = value["agent_context_id"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListChangeSetOperationsRequest:
    out: ListChangeSetOperationsRequest = {}  # type: ignore[typeddict-item]
    if data.get("changeSetId") is not None:
        out["change_set_id"] = data["changeSetId"]
    else:
        out["change_set_id"] = ""
    if data.get("agentContextId") is not None:
        out["agent_context_id"] = data["agentContextId"]
    else:
        out["agent_context_id"] = ""
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
