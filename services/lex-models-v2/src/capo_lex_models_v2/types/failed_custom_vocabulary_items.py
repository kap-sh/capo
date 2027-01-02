"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#FailedCustomVocabularyItems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.failed_custom_vocabulary_item

FailedCustomVocabularyItems: TypeAlias = list[
    "capo_lex_models_v2.types.failed_custom_vocabulary_item.FailedCustomVocabularyItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FailedCustomVocabularyItems:
    import capo_lex_models_v2.types.failed_custom_vocabulary_item

    out: FailedCustomVocabularyItems = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_models_v2.types.failed_custom_vocabulary_item._deserialize_json(
                item
            )
        )
    return out
