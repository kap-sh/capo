"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#SearchResultContentBlocks``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.search_result_content_block

SearchResultContentBlocks: TypeAlias = list[
    "capo_bedrock_runtime.types.search_result_content_block.SearchResultContentBlock"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SearchResultContentBlocks) -> list:
    import capo_bedrock_runtime.types.search_result_content_block

    out: list = []
    for item in value:
        out.append(
            capo_bedrock_runtime.types.search_result_content_block._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> SearchResultContentBlocks:
    import capo_bedrock_runtime.types.search_result_content_block

    out: SearchResultContentBlocks = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_runtime.types.search_result_content_block._deserialize_json(
                item
            )
        )
    return out
