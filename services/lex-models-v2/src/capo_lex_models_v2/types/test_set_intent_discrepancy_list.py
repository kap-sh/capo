"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#TestSetIntentDiscrepancyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.test_set_intent_discrepancy_item

TestSetIntentDiscrepancyList: TypeAlias = list[
    "capo_lex_models_v2.types.test_set_intent_discrepancy_item.TestSetIntentDiscrepancyItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TestSetIntentDiscrepancyList:
    import capo_lex_models_v2.types.test_set_intent_discrepancy_item

    out: TestSetIntentDiscrepancyList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_models_v2.types.test_set_intent_discrepancy_item._deserialize_json(
                item
            )
        )
    return out
