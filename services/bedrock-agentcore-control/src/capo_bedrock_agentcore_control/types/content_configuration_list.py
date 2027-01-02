"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#ContentConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.content_configuration

ContentConfigurationList: TypeAlias = list[
    "capo_bedrock_agentcore_control.types.content_configuration.ContentConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ContentConfigurationList) -> list:
    import capo_bedrock_agentcore_control.types.content_configuration

    out: list = []
    for item in value:
        out.append(
            capo_bedrock_agentcore_control.types.content_configuration._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> ContentConfigurationList:
    import capo_bedrock_agentcore_control.types.content_configuration

    out: ContentConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agentcore_control.types.content_configuration._deserialize_json(
                item
            )
        )
    return out
