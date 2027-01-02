"""Generated from Smithy shape ``com.amazonaws.bedrockagent#HierarchicalChunkingLevelConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agent.types.hierarchical_chunking_level_configuration

HierarchicalChunkingLevelConfigurations: TypeAlias = list[
    "capo_bedrock_agent.types.hierarchical_chunking_level_configuration.HierarchicalChunkingLevelConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: HierarchicalChunkingLevelConfigurations) -> list:
    import capo_bedrock_agent.types.hierarchical_chunking_level_configuration

    out: list = []
    for item in value:
        out.append(
            capo_bedrock_agent.types.hierarchical_chunking_level_configuration._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> HierarchicalChunkingLevelConfigurations:
    import capo_bedrock_agent.types.hierarchical_chunking_level_configuration

    out: HierarchicalChunkingLevelConfigurations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agent.types.hierarchical_chunking_level_configuration._deserialize_json(
                item
            )
        )
    return out
