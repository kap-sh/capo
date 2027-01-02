"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#BuiltInSlotTypeSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.built_in_slot_type_summary

BuiltInSlotTypeSummaryList: TypeAlias = list[
    "capo_lex_models_v2.types.built_in_slot_type_summary.BuiltInSlotTypeSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BuiltInSlotTypeSummaryList:
    import capo_lex_models_v2.types.built_in_slot_type_summary

    out: BuiltInSlotTypeSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_models_v2.types.built_in_slot_type_summary._deserialize_json(item)
        )
    return out
