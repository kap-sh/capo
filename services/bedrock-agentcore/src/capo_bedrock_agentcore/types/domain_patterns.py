"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#DomainPatterns``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.domain_pattern

DomainPatterns: TypeAlias = list[
    "capo_bedrock_agentcore.types.domain_pattern.DomainPattern"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DomainPatterns) -> list:
    return list(value)


def _deserialize_json(data: list) -> DomainPatterns:
    return [item for item in data if item is not None]
