"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#SlotHintsIntentMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.name
    import capo_lex_models_v2.types.slot_hints_slot_map

SlotHintsIntentMap: TypeAlias = dict[
    "capo_lex_models_v2.types.name.Name",
    "capo_lex_models_v2.types.slot_hints_slot_map.SlotHintsSlotMap",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SlotHintsIntentMap:
    out: SlotHintsIntentMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_lex_models_v2.types.slot_hints_slot_map

        out[key] = capo_lex_models_v2.types.slot_hints_slot_map._deserialize_json(value)
    return out
