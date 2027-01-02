"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#Descriptors``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.a2a_descriptor
    import capo_bedrock_agentcore.types.agent_skills_descriptor
    import capo_bedrock_agentcore.types.custom_descriptor
    import capo_bedrock_agentcore.types.mcp_descriptor


class Descriptors(TypedDict, closed=True):
    mcp: NotRequired["capo_bedrock_agentcore.types.mcp_descriptor.McpDescriptor"]
    """<p> The MCP (Model Context Protocol) descriptor configuration. Populated when the record's <code>descriptorType</code> is <code>MCP</code>.</p>"""
    a2a: NotRequired["capo_bedrock_agentcore.types.a2a_descriptor.A2aDescriptor"]
    """<p> The A2A (Agent-to-Agent) descriptor configuration. Populated when the record's <code>descriptorType</code> is <code>A2A</code>.</p>"""
    custom: NotRequired[
        "capo_bedrock_agentcore.types.custom_descriptor.CustomDescriptor"
    ]
    """<p> The custom descriptor configuration. Populated when the record's <code>descriptorType</code> is <code>CUSTOM</code>.</p>"""
    agent_skills: NotRequired[
        "capo_bedrock_agentcore.types.agent_skills_descriptor.AgentSkillsDescriptor"
    ]
    """<p> The agent skills descriptor configuration. Populated when the record's <code>descriptorType</code> is <code>AGENT_SKILLS</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Descriptors:
    out: Descriptors = {}  # type: ignore[typeddict-item]
    if data.get("mcp") is not None:
        import capo_bedrock_agentcore.types.mcp_descriptor

        out["mcp"] = capo_bedrock_agentcore.types.mcp_descriptor._deserialize_json(
            data["mcp"]
        )
    if data.get("a2a") is not None:
        import capo_bedrock_agentcore.types.a2a_descriptor

        out["a2a"] = capo_bedrock_agentcore.types.a2a_descriptor._deserialize_json(
            data["a2a"]
        )
    if data.get("custom") is not None:
        import capo_bedrock_agentcore.types.custom_descriptor

        out["custom"] = (
            capo_bedrock_agentcore.types.custom_descriptor._deserialize_json(
                data["custom"]
            )
        )
    if data.get("agentSkills") is not None:
        import capo_bedrock_agentcore.types.agent_skills_descriptor

        out["agent_skills"] = (
            capo_bedrock_agentcore.types.agent_skills_descriptor._deserialize_json(
                data["agentSkills"]
            )
        )
    return out
