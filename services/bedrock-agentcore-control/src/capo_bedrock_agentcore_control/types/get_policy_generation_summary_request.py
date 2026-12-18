"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#GetPolicyGenerationSummaryRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.resource_id


class GetPolicyGenerationSummaryRequest(TypedDict, closed=True):
    policy_generation_id: "capo_bedrock_agentcore_control.types.resource_id.ResourceId"
    """<p>The unique identifier of the policy generation request to retrieve the summary for.</p>"""
    policy_engine_id: "capo_bedrock_agentcore_control.types.resource_id.ResourceId"
    """<p>The identifier of the policy engine associated with the policy generation request.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetPolicyGenerationSummaryRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetPolicyGenerationSummaryRequest:
    out: GetPolicyGenerationSummaryRequest = {}  # type: ignore[typeddict-item]
    if data.get("policyGenerationId") is not None:
        out["policy_generation_id"] = data["policyGenerationId"]
    else:
        out["policy_generation_id"] = ""
    if data.get("policyEngineId") is not None:
        out["policy_engine_id"] = data["policyEngineId"]
    else:
        out["policy_engine_id"] = ""
    return out
