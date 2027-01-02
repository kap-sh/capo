"""Generated from Smithy shape ``com.amazonaws.context#DisassociateCurationPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.agent_context_identifier
    import capo_context.types.curation_policy_id


class DisassociateCurationPolicyRequest(TypedDict, closed=True):
    agent_context_id: (
        "capo_context.types.agent_context_identifier.AgentContextIdentifier"
    )
    """<p>The agent context to unlink the policy from, by its ID or ARN.</p>"""
    curation_policy_id: "capo_context.types.curation_policy_id.CurationPolicyId"
    """<p>The ID of the curation policy to disassociate from the agent context.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DisassociateCurationPolicyRequest) -> dict:
    out: dict = {}
    out["agentContextId"] = value["agent_context_id"]
    out["curationPolicyId"] = value["curation_policy_id"]
    return out
