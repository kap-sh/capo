"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#SlotPrioritiesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.slot_priority

SlotPrioritiesList: TypeAlias = list[
    "capo_lex_models_v2.types.slot_priority.SlotPriority"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SlotPrioritiesList) -> list:
    import capo_lex_models_v2.types.slot_priority

    out: list = []
    for item in value:
        out.append(capo_lex_models_v2.types.slot_priority._serialize_json(item))
    return out


def _deserialize_json(data: list) -> SlotPrioritiesList:
    import capo_lex_models_v2.types.slot_priority

    out: SlotPrioritiesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lex_models_v2.types.slot_priority._deserialize_json(item))
    return out
