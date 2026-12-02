"""Generated from Smithy shape ``com.amazonaws.context#AcceptCurationProposalRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.agent_context_identifier
    import capo_context.types.client_token
    import capo_context.types.curation_proposal_id
    import capo_context.types.curation_proposal_revision


class AcceptCurationProposalRequest(TypedDict, closed=True):
    curation_proposal_id: "capo_context.types.curation_proposal_id.CurationProposalId"
    """<p>The ID of the proposal to accept.</p>"""
    agent_context_id: (
        "capo_context.types.agent_context_identifier.AgentContextIdentifier"
    )
    """<p>The agent context that the proposal belongs to, by its ID or ARN. If the proposal belongs to another agent context, the request fails with <code>ResourceNotFoundException</code>.</p>"""
    revision_id: (
        "capo_context.types.curation_proposal_revision.CurationProposalRevision"
    )
    """<p>The revisionId the curator observed. A mismatch means a stale view.</p>"""
    client_token: NotRequired["capo_context.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to make the request idempotent. For 8 hours, a retry with the same token returns the proposal's current state, and the same token used with another proposal returns a <code>ValidationException</code>.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AcceptCurationProposalRequest) -> dict:
    out: dict = {}
    out["curationProposalId"] = value["curation_proposal_id"]
    out["agentContextId"] = value["agent_context_id"]
    out["revisionId"] = value["revision_id"]
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out


def deserialize_cbor(data: dict) -> AcceptCurationProposalRequest:
    out: AcceptCurationProposalRequest = {}  # type: ignore[typeddict-item]
    if data.get("curationProposalId") is not None:
        out["curation_proposal_id"] = data["curationProposalId"]
    else:
        out["curation_proposal_id"] = ""
    if data.get("agentContextId") is not None:
        out["agent_context_id"] = data["agentContextId"]
    else:
        out["agent_context_id"] = ""
    if data.get("revisionId") is not None:
        out["revision_id"] = data["revisionId"]
    else:
        out["revision_id"] = ""
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    return out
