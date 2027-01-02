"""Generated from Smithy shape ``com.amazonaws.quicksight#StarterPromptList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.starter_prompt

StarterPromptList: TypeAlias = list[
    "capo_quicksight.types.starter_prompt.StarterPrompt"
]


# --- restJson1 ser/de ---
def _serialize_json(value: StarterPromptList) -> list:
    return list(value)


def _deserialize_json(data: list) -> StarterPromptList:
    return [item for item in data if item is not None]
