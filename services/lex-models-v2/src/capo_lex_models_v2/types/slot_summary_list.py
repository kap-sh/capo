"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#SlotSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.slot_summary

SlotSummaryList: TypeAlias = list["capo_lex_models_v2.types.slot_summary.SlotSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SlotSummaryList:
    import capo_lex_models_v2.types.slot_summary

    out: SlotSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lex_models_v2.types.slot_summary._deserialize_json(item))
    return out
