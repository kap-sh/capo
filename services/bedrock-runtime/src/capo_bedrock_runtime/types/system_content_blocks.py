"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#SystemContentBlocks``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.system_content_block

SystemContentBlocks: TypeAlias = list[
    "capo_bedrock_runtime.types.system_content_block.SystemContentBlock"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SystemContentBlocks) -> list:
    import capo_bedrock_runtime.types.system_content_block

    out: list = []
    for item in value:
        out.append(
            capo_bedrock_runtime.types.system_content_block._serialize_json(item)
        )
    return out


def _redact_sensitive(value: SystemContentBlocks) -> list[Any]:
    import capo_bedrock_runtime.types.system_content_block

    return [
        capo_bedrock_runtime.types.system_content_block._redact_sensitive(item)
        for item in value
    ]
