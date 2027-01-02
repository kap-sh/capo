"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#Tools``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.tool

Tools: TypeAlias = list["capo_bedrock_runtime.types.tool.Tool"]


# --- restJson1 ser/de ---
def _serialize_json(value: Tools) -> list:
    import capo_bedrock_runtime.types.tool

    out: list = []
    for item in value:
        out.append(capo_bedrock_runtime.types.tool._serialize_json(item))
    return out
