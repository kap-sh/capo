"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#PutResourcePolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.bedrock_agentcore_resource_arn
    import capo_bedrock_agentcore_control.types.resource_policy_body


class PutResourcePolicyRequest(TypedDict, closed=True):
    resource_arn: "capo_bedrock_agentcore_control.types.bedrock_agentcore_resource_arn.BedrockAgentcoreResourceArn"
    """<p>The Amazon Resource Name (ARN) of the resource for which to create or update the resource policy.</p>"""
    policy: (
        "capo_bedrock_agentcore_control.types.resource_policy_body.ResourcePolicyBody"
    )
    """<p>The resource policy to create or update.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutResourcePolicyRequest) -> dict:
    out: dict = {}
    out["policy"] = value["policy"]
    return out
