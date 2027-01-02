"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#SlotHintsSlotMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.name
    import capo_lex_models_v2.types.runtime_hint_details

SlotHintsSlotMap: TypeAlias = dict[
    "capo_lex_models_v2.types.name.Name",
    "capo_lex_models_v2.types.runtime_hint_details.RuntimeHintDetails",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SlotHintsSlotMap:
    out: SlotHintsSlotMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_lex_models_v2.types.runtime_hint_details

        out[key] = capo_lex_models_v2.types.runtime_hint_details._deserialize_json(
            value
        )
    return out
