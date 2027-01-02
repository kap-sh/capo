"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#SlotTypeSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.slot_type_summary

SlotTypeSummaryList: TypeAlias = list[
    "capo_lex_models_v2.types.slot_type_summary.SlotTypeSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SlotTypeSummaryList:
    import capo_lex_models_v2.types.slot_type_summary

    out: SlotTypeSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lex_models_v2.types.slot_type_summary._deserialize_json(item))
    return out
