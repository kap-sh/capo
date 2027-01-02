"""Generated from Smithy shape ``com.amazonaws.bedrockagent#PromptMetadataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agent.types.prompt_metadata_entry

PromptMetadataList: TypeAlias = list[
    "capo_bedrock_agent.types.prompt_metadata_entry.PromptMetadataEntry"
]


# --- restJson1 ser/de ---
def _serialize_json(value: PromptMetadataList) -> list:
    import capo_bedrock_agent.types.prompt_metadata_entry

    out: list = []
    for item in value:
        out.append(capo_bedrock_agent.types.prompt_metadata_entry._serialize_json(item))
    return out


def _deserialize_json(data: list) -> PromptMetadataList:
    import capo_bedrock_agent.types.prompt_metadata_entry

    out: PromptMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agent.types.prompt_metadata_entry._deserialize_json(item)
        )
    return out
