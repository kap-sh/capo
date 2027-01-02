"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#GetResourcePolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.bedrock_agentcore_resource_arn


class GetResourcePolicyRequest(TypedDict, closed=True):
    resource_arn: "capo_bedrock_agentcore_control.types.bedrock_agentcore_resource_arn.BedrockAgentcoreResourceArn"
    """<p>The Amazon Resource Name (ARN) of the resource for which to retrieve the resource policy.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetResourcePolicyRequest) -> dict:
    out: dict = {}
    return out
