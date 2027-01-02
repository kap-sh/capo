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
def _serialize_json(value: GetPolicyGenerationSummaryRequest) -> dict:
    out: dict = {}
    return out
