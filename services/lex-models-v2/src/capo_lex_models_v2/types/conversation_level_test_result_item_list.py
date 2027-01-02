"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#ConversationLevelTestResultItemList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.conversation_level_test_result_item

ConversationLevelTestResultItemList: TypeAlias = list[
    "capo_lex_models_v2.types.conversation_level_test_result_item.ConversationLevelTestResultItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConversationLevelTestResultItemList:
    import capo_lex_models_v2.types.conversation_level_test_result_item

    out: ConversationLevelTestResultItemList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_models_v2.types.conversation_level_test_result_item._deserialize_json(
                item
            )
        )
    return out
