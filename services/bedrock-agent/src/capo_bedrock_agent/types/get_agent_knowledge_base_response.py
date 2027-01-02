"""Generated from Smithy shape ``com.amazonaws.bedrockagent#GetAgentKnowledgeBaseResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_bedrock_agent.errors import DeserializationError

if TYPE_CHECKING:
    import capo_bedrock_agent.types.agent_knowledge_base


class GetAgentKnowledgeBaseResponse(TypedDict, closed=True):
    agent_knowledge_base: (
        "capo_bedrock_agent.types.agent_knowledge_base.AgentKnowledgeBase"
    )
    """<p>Contains details about a knowledge base attached to an agent.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetAgentKnowledgeBaseResponse:
    out: GetAgentKnowledgeBaseResponse = {}  # type: ignore[typeddict-item]
    if data.get("agentKnowledgeBase") is not None:
        import capo_bedrock_agent.types.agent_knowledge_base

        out["agent_knowledge_base"] = (
            capo_bedrock_agent.types.agent_knowledge_base._deserialize_json(
                data["agentKnowledgeBase"]
            )
        )
    else:
        raise DeserializationError(
            "GetAgentKnowledgeBaseResponse.agent_knowledge_base required"
        )
    return out
