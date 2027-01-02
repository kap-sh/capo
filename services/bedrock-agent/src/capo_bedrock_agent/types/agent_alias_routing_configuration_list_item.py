"""Generated from Smithy shape ``com.amazonaws.bedrockagent#AgentAliasRoutingConfigurationListItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent.types.provisioned_model_identifier
    import capo_bedrock_agent.types.version


class AgentAliasRoutingConfigurationListItem(TypedDict, closed=True):
    agent_version: NotRequired["capo_bedrock_agent.types.version.Version"]
    """<p>The version of the agent with which the alias is associated.</p>"""
    provisioned_throughput: NotRequired[
        "capo_bedrock_agent.types.provisioned_model_identifier.ProvisionedModelIdentifier"
    ]
    """<p>Information on the Provisioned Throughput assigned to an agent alias.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AgentAliasRoutingConfigurationListItem) -> dict:
    out: dict = {}
    if "agent_version" in value:
        out["agentVersion"] = value["agent_version"]
    if "provisioned_throughput" in value:
        out["provisionedThroughput"] = value["provisioned_throughput"]
    return out


def _deserialize_json(data: dict) -> AgentAliasRoutingConfigurationListItem:
    out: AgentAliasRoutingConfigurationListItem = {}  # type: ignore[typeddict-item]
    if data.get("agentVersion") is not None:
        out["agent_version"] = data["agentVersion"]
    if data.get("provisionedThroughput") is not None:
        out["provisioned_throughput"] = data["provisionedThroughput"]
    return out
