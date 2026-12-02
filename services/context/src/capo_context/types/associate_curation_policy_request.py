"""Generated from Smithy shape ``com.amazonaws.context#AssociateCurationPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.agent_context_identifier
    import capo_context.types.curation_policy_id


class AssociateCurationPolicyRequest(TypedDict, closed=True):
    agent_context_id: (
        "capo_context.types.agent_context_identifier.AgentContextIdentifier"
    )
    """<p>The agent context, by its ID or ARN.</p>"""
    curation_policy_id: "capo_context.types.curation_policy_id.CurationPolicyId"
    """<p>The ID of the curation policy to associate with the agent context. If the policy doesn't exist in your account, the request fails with <code>ResourceNotFoundException</code>. If it was deleted, the request fails with <code>ConflictException</code>.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AssociateCurationPolicyRequest) -> dict:
    out: dict = {}
    out["agentContextId"] = value["agent_context_id"]
    out["curationPolicyId"] = value["curation_policy_id"]
    return out


def deserialize_cbor(data: dict) -> AssociateCurationPolicyRequest:
    out: AssociateCurationPolicyRequest = {}  # type: ignore[typeddict-item]
    if data.get("agentContextId") is not None:
        out["agent_context_id"] = data["agentContextId"]
    else:
        out["agent_context_id"] = ""
    if data.get("curationPolicyId") is not None:
        out["curation_policy_id"] = data["curationPolicyId"]
    else:
        out["curation_policy_id"] = ""
    return out
