"""Generated from Smithy shape ``com.amazonaws.context#GetCurationProposalRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.agent_context_identifier
    import capo_context.types.curation_proposal_id


class GetCurationProposalRequest(TypedDict, closed=True):
    agent_context_id: (
        "capo_context.types.agent_context_identifier.AgentContextIdentifier"
    )
    """<p>The agent context that the proposal belongs to, by its ID or ARN. If the proposal belongs to another agent context, the request fails with <code>ResourceNotFoundException</code>.</p>"""
    curation_proposal_id: "capo_context.types.curation_proposal_id.CurationProposalId"
    """<p>The proposal to fetch, by its opaque instance ID.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetCurationProposalRequest) -> dict:
    out: dict = {}
    out["agentContextId"] = value["agent_context_id"]
    out["curationProposalId"] = value["curation_proposal_id"]
    return out
