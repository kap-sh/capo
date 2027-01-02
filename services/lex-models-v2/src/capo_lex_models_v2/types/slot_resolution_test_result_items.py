"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#SlotResolutionTestResultItems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.slot_resolution_test_result_item

SlotResolutionTestResultItems: TypeAlias = list[
    "capo_lex_models_v2.types.slot_resolution_test_result_item.SlotResolutionTestResultItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SlotResolutionTestResultItems:
    import capo_lex_models_v2.types.slot_resolution_test_result_item

    out: SlotResolutionTestResultItems = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_models_v2.types.slot_resolution_test_result_item._deserialize_json(
                item
            )
        )
    return out
