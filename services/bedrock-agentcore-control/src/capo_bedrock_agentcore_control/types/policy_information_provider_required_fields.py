"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#PolicyInformationProviderRequiredFields``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.string

PolicyInformationProviderRequiredFields: TypeAlias = list[
    "capo_bedrock_agentcore_control.types.string.String"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PolicyInformationProviderRequiredFields:
    return [item for item in data if item is not None]
