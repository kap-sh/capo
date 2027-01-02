"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#IntentLevelSlotResolutionTestResultItemList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.intent_level_slot_resolution_test_result_item

IntentLevelSlotResolutionTestResultItemList: TypeAlias = list[
    "capo_lex_models_v2.types.intent_level_slot_resolution_test_result_item.IntentLevelSlotResolutionTestResultItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IntentLevelSlotResolutionTestResultItemList:
    import capo_lex_models_v2.types.intent_level_slot_resolution_test_result_item

    out: IntentLevelSlotResolutionTestResultItemList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_models_v2.types.intent_level_slot_resolution_test_result_item._deserialize_json(
                item
            )
        )
    return out
