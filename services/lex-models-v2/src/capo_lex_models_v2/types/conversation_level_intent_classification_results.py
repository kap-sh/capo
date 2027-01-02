"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#ConversationLevelIntentClassificationResults``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.conversation_level_intent_classification_result_item

ConversationLevelIntentClassificationResults: TypeAlias = list[
    "capo_lex_models_v2.types.conversation_level_intent_classification_result_item.ConversationLevelIntentClassificationResultItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConversationLevelIntentClassificationResults:
    import capo_lex_models_v2.types.conversation_level_intent_classification_result_item

    out: ConversationLevelIntentClassificationResults = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_models_v2.types.conversation_level_intent_classification_result_item._deserialize_json(
                item
            )
        )
    return out
