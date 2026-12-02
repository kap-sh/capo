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
def serialize_cbor(value: DisassociateCurationPolicyRequest) -> dict:
    out: dict = {}
    out["agentContextId"] = value["agent_context_id"]
    out["curationPolicyId"] = value["curation_policy_id"]
    return out


def deserialize_cbor(data: dict) -> DisassociateCurationPolicyRequest:
    out: DisassociateCurationPolicyRequest = {}  # type: ignore[typeddict-item]
    if data.get("agentContextId") is not None:
        out["agent_context_id"] = data["agentContextId"]
    else:
        out["agent_context_id"] = ""
    if data.get("curationPolicyId") is not None:
        out["curation_policy_id"] = data["curationPolicyId"]
    else:
        out["curation_policy_id"] = ""
    return out
