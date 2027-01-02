"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#UtteranceLevelTestResultItemList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.utterance_level_test_result_item

UtteranceLevelTestResultItemList: TypeAlias = list[
    "capo_lex_models_v2.types.utterance_level_test_result_item.UtteranceLevelTestResultItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UtteranceLevelTestResultItemList:
    import capo_lex_models_v2.types.utterance_level_test_result_item

    out: UtteranceLevelTestResultItemList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_models_v2.types.utterance_level_test_result_item._deserialize_json(
                item
            )
        )
    return out
