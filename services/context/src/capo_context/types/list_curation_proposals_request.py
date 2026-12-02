"""Generated from Smithy shape ``com.amazonaws.context#ListCurationProposalsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.access_control
    import capo_context.types.agent_context_identifier
    import capo_context.types.curation_proposal_status
    import capo_context.types.max_results
    import capo_context.types.pagination_token


class ListCurationProposalsRequest(TypedDict, closed=True):
    agent_context_id: (
        "capo_context.types.agent_context_identifier.AgentContextIdentifier"
    )
    """<p>The agent context whose proposals you want to list, by its ID or ARN.</p>"""
    status: "capo_context.types.curation_proposal_status.CurationProposalStatus"
    """<p>The status to scope the queue to, for example, PENDING_REVIEW for the review queue. Required: a request lists one status, so list each status you want in its own request.</p> <p>Valid values:</p> <ul> <li> <p> <code>PENDING_REVIEW</code> - Waiting for a curator's decision. The only status Accept and Reject act on.</p> </li> <li> <p> <code>APPROVED</code> - A curator accepted it. Its change set is published or publishing.</p> </li> <li> <p> <code>REJECTED</code> - Closed without applying its change set: a curator rejected it, or the service did when a holding policy's review window passed with no decision (<code>statusReasonCode</code> REQUEST_EXPIRED).</p> </li> <li> <p> <code>SUPERSEDED</code> - A newer proposal for the same document replaced it.</p> </li> <li> <p> <code>FAILED</code> - The proposal was accepted, but publishing its change set failed. This status is final. To apply the change, submit it again.</p> </li> <li> <p> <code>PUBLISHING</code> - Accepted and publishing asynchronously (an ontology-schema publish). The status then changes to APPROVED or FAILED.</p> </li> <li> <p> <code>ARCHIVED</code> - The connection that produced it was removed from the agent context. <code>statusReason.code</code> is CONNECTION_REMOVED.</p> </li> </ul>"""
    access_control: NotRequired["capo_context.types.access_control.AccessControl"]
    """<p>The <code>accessControl</code> value to list proposals for. If you omit it, every proposal in the status is listed, each with its <code>accessControl</code>. If you specify a value that isn't listed, the request fails with <code>ValidationException</code>.</p> <p>Valid values:</p> <ul> <li> <p> <code>ACL_RESTRICTED</code> - Only an allowed end user can read the content (its operations), and the change set can't be edited. Every caller can read its metadata, and its proposal's <code>title</code> names no nodes or edges.</p> </li> <li> <p> <code>NO_ACL</code> - Every caller can read the content.</p> </li> </ul>"""
    max_results: NotRequired["capo_context.types.max_results.MaxResults"]
    """<p>Maximum number of results per page (upper bound, not a target). The service might return fewer. Defaults to 50. A value outside 1–100 fails with <code>ValidationException</code>.</p>"""
    next_token: NotRequired["capo_context.types.pagination_token.PaginationToken"]
    """<p>Opaque pagination cursor from a prior response. Omit for the first page.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListCurationProposalsRequest) -> dict:
    out: dict = {}
    out["agentContextId"] = value["agent_context_id"]
    import capo_context.types.curation_proposal_status

    out["status"] = capo_context.types.curation_proposal_status.serialize_cbor(
        value["status"]
    )
    if "access_control" in value:
        import capo_context.types.access_control

        out["accessControl"] = capo_context.types.access_control.serialize_cbor(
            value["access_control"]
        )
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListCurationProposalsRequest:
    out: ListCurationProposalsRequest = {}  # type: ignore[typeddict-item]
    if data.get("agentContextId") is not None:
        out["agent_context_id"] = data["agentContextId"]
    else:
        out["agent_context_id"] = ""
    if data.get("status") is not None:
        import capo_context.types.curation_proposal_status

        out["status"] = capo_context.types.curation_proposal_status.deserialize_cbor(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_context.types.curation_proposal_status.CurationProposalStatus", ""
        )
    if data.get("accessControl") is not None:
        import capo_context.types.access_control

        out["access_control"] = capo_context.types.access_control.deserialize_cbor(
            data["accessControl"]
        )
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
