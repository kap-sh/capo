"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#ContentBlocks``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.content_block

ContentBlocks: TypeAlias = list["capo_bedrock_runtime.types.content_block.ContentBlock"]


# --- restJson1 ser/de ---
def _serialize_json(value: ContentBlocks) -> list:
    import capo_bedrock_runtime.types.content_block

    out: list = []
    for item in value:
        out.append(capo_bedrock_runtime.types.content_block._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ContentBlocks:
    import capo_bedrock_runtime.types.content_block

    out: ContentBlocks = []
    for item in data:
        if item is None:
            continue
        out.append(capo_bedrock_runtime.types.content_block._deserialize_json(item))
    return out


def _redact_sensitive(value: ContentBlocks) -> list[Any]:
    import capo_bedrock_runtime.types.content_block

    return [
        capo_bedrock_runtime.types.content_block._redact_sensitive(item)
        for item in value
    ]
