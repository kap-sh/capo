"""Generated from Smithy shape ``com.amazonaws.qconnect#AIPromptTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qconnect.types.ai_prompt_type

AIPromptTypeList: TypeAlias = list["capo_qconnect.types.ai_prompt_type.AIPromptType"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AIPromptTypeList:
    return [item for item in data if item is not None]
