"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#TagList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.tag

TagList: TypeAlias = list["capo_bedrock_runtime.types.tag.Tag"]


# --- restJson1 ser/de ---
def _serialize_json(value: TagList) -> list:
    import capo_bedrock_runtime.types.tag

    out: list = []
    for item in value:
        out.append(capo_bedrock_runtime.types.tag._serialize_json(item))
    return out
