"""Generated from Smithy shape ``com.amazonaws.context#AssociateCurationPolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.agent_context_identifier
    import capo_context.types.curation_policy_id


class AssociateCurationPolicyResponse(TypedDict, closed=True):
    agent_context_id: (
        "capo_context.types.agent_context_identifier.AgentContextIdentifier"
    )
    """<p>The agent context's ID.</p>"""
    curation_policy_id: "capo_context.types.curation_policy_id.CurationPolicyId"
    """<p>The ID of the curation policy that is associated with the agent context.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AssociateCurationPolicyResponse) -> dict:
    out: dict = {}
    out["agentContextId"] = value["agent_context_id"]
    out["curationPolicyId"] = value["curation_policy_id"]
    return out


def deserialize_cbor(data: dict) -> AssociateCurationPolicyResponse:
    out: AssociateCurationPolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("agentContextId") is not None:
        out["agent_context_id"] = data["agentContextId"]
    else:
        out["agent_context_id"] = ""
    if data.get("curationPolicyId") is not None:
        out["curation_policy_id"] = data["curationPolicyId"]
    else:
        out["curation_policy_id"] = ""
    return out
