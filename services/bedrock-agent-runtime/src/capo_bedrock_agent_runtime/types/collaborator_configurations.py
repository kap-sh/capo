"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#CollaboratorConfigurations``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.collaborator_configuration

CollaboratorConfigurations: TypeAlias = list[
    "capo_bedrock_agent_runtime.types.collaborator_configuration.CollaboratorConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CollaboratorConfigurations) -> list:
    import capo_bedrock_agent_runtime.types.collaborator_configuration

    out: list = []
    for item in value:
        out.append(
            capo_bedrock_agent_runtime.types.collaborator_configuration._serialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: CollaboratorConfigurations) -> list[Any]:
    import capo_bedrock_agent_runtime.types.collaborator_configuration

    return [
        capo_bedrock_agent_runtime.types.collaborator_configuration._redact_sensitive(
            item
        )
        for item in value
    ]
