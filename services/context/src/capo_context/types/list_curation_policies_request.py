"""Generated from Smithy shape ``com.amazonaws.context#ListCurationPoliciesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.agent_context_identifier
    import capo_context.types.curation_policy_status_filter
    import capo_context.types.max_results
    import capo_context.types.pagination_token


class ListCurationPoliciesRequest(TypedDict, closed=True):
    agent_context_id: NotRequired[
        "capo_context.types.agent_context_identifier.AgentContextIdentifier"
    ]
    """<p>The agent context whose associated policies you want to list, by its ID or ARN. If you omit it, every policy in your account is listed.</p>"""
    status: NotRequired[
        "capo_context.types.curation_policy_status_filter.CurationPolicyStatusFilter"
    ]
    """<p>Return only policies with this status. If you omit it, policies in both statuses are returned.</p> <p>Valid values:</p> <ul> <li> <p> <code>DRAFT</code> - Policies that have never been published.</p> </li> <li> <p> <code>ACTIVE</code> - Policies with a published version.</p> </li> </ul>"""
    max_results: NotRequired["capo_context.types.max_results.MaxResults"]
    """<p>Maximum number of results per page (upper bound, not a target). The service might return fewer. Defaults to 50. A value outside 1–100 fails with <code>ValidationException</code>.</p>"""
    next_token: NotRequired["capo_context.types.pagination_token.PaginationToken"]
    """<p>Opaque pagination cursor from a prior response. Omit for the first page.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListCurationPoliciesRequest) -> dict:
    out: dict = {}
    if "agent_context_id" in value:
        out["agentContextId"] = value["agent_context_id"]
    if "status" in value:
        import capo_context.types.curation_policy_status_filter

        out["status"] = capo_context.types.curation_policy_status_filter.serialize_cbor(
            value["status"]
        )
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListCurationPoliciesRequest:
    out: ListCurationPoliciesRequest = {}  # type: ignore[typeddict-item]
    if data.get("agentContextId") is not None:
        out["agent_context_id"] = data["agentContextId"]
    if data.get("status") is not None:
        import capo_context.types.curation_policy_status_filter

        out["status"] = (
            capo_context.types.curation_policy_status_filter.deserialize_cbor(
                data["status"]
            )
        )
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
