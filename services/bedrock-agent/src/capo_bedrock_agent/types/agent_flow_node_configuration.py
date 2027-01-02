"""Generated from Smithy shape ``com.amazonaws.bedrockagent#AgentFlowNodeConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent.types.flow_agent_alias_arn


class AgentFlowNodeConfiguration(TypedDict, closed=True):
    agent_alias_arn: "capo_bedrock_agent.types.flow_agent_alias_arn.FlowAgentAliasArn"
    """<p>The Amazon Resource Name (ARN) of the alias of the agent to invoke.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AgentFlowNodeConfiguration) -> dict:
    out: dict = {}
    out["agentAliasArn"] = value.get("agent_alias_arn", "")
    return out


def _deserialize_json(data: dict) -> AgentFlowNodeConfiguration:
    out: AgentFlowNodeConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("agentAliasArn") is not None:
        out["agent_alias_arn"] = data["agentAliasArn"]
    else:
        out["agent_alias_arn"] = ""
    return out
