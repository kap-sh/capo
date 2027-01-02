"""Generated from Smithy shape ``com.amazonaws.bedrockagent#MetadataAttributes``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agent.types.metadata_attribute

MetadataAttributes: TypeAlias = list[
    "capo_bedrock_agent.types.metadata_attribute.MetadataAttribute"
]


# --- restJson1 ser/de ---
def _serialize_json(value: MetadataAttributes) -> list:
    import capo_bedrock_agent.types.metadata_attribute

    out: list = []
    for item in value:
        out.append(capo_bedrock_agent.types.metadata_attribute._serialize_json(item))
    return out


def _redact_sensitive(value: MetadataAttributes) -> list[Any]:
    import capo_bedrock_agent.types.metadata_attribute

    return [
        capo_bedrock_agent.types.metadata_attribute._redact_sensitive(item)
        for item in value
    ]
