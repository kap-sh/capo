"""Generated from Smithy shape ``com.amazonaws.bedrockagent#AgentAliasRoutingConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agent.types.agent_alias_routing_configuration_list_item

AgentAliasRoutingConfiguration: TypeAlias = list[
    "capo_bedrock_agent.types.agent_alias_routing_configuration_list_item.AgentAliasRoutingConfigurationListItem"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AgentAliasRoutingConfiguration) -> list:
    import capo_bedrock_agent.types.agent_alias_routing_configuration_list_item

    out: list = []
    for item in value:
        out.append(
            capo_bedrock_agent.types.agent_alias_routing_configuration_list_item._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> AgentAliasRoutingConfiguration:
    import capo_bedrock_agent.types.agent_alias_routing_configuration_list_item

    out: AgentAliasRoutingConfiguration = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agent.types.agent_alias_routing_configuration_list_item._deserialize_json(
                item
            )
        )
    return out
