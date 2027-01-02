"""Generated from Smithy shape ``com.amazonaws.quicksight#CustomInstructionList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.custom_instruction

CustomInstructionList: TypeAlias = list[
    "capo_quicksight.types.custom_instruction.CustomInstruction"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CustomInstructionList) -> list:
    import capo_quicksight.types.custom_instruction

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.custom_instruction._serialize_json(item))
    return out


def _deserialize_json(data: list) -> CustomInstructionList:
    import capo_quicksight.types.custom_instruction

    out: CustomInstructionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.custom_instruction._deserialize_json(item))
    return out


def _redact_sensitive(value: CustomInstructionList) -> list[Any]:
    import capo_quicksight.types.custom_instruction

    return [
        capo_quicksight.types.custom_instruction._redact_sensitive(item)
        for item in value
    ]
