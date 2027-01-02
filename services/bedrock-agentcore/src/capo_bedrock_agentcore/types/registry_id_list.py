"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#RegistryIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.registry_identifier

RegistryIdList: TypeAlias = list[
    "capo_bedrock_agentcore.types.registry_identifier.RegistryIdentifier"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RegistryIdList) -> list:
    return list(value)
