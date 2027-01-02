"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#TestSetSlotDiscrepancyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.test_set_slot_discrepancy_item

TestSetSlotDiscrepancyList: TypeAlias = list[
    "capo_lex_models_v2.types.test_set_slot_discrepancy_item.TestSetSlotDiscrepancyItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TestSetSlotDiscrepancyList:
    import capo_lex_models_v2.types.test_set_slot_discrepancy_item

    out: TestSetSlotDiscrepancyList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_models_v2.types.test_set_slot_discrepancy_item._deserialize_json(
                item
            )
        )
    return out
