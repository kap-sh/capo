"""Generated from Smithy shape ``com.amazonaws.connect#PromptList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.prompt

PromptList: TypeAlias = list["capo_connect.types.prompt.Prompt"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PromptList:
    import capo_connect.types.prompt

    out: PromptList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.prompt._deserialize_json(item))
    return out
