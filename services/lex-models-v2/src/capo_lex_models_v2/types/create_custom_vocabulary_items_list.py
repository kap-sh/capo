"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#CreateCustomVocabularyItemsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.new_custom_vocabulary_item

CreateCustomVocabularyItemsList: TypeAlias = list[
    "capo_lex_models_v2.types.new_custom_vocabulary_item.NewCustomVocabularyItem"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CreateCustomVocabularyItemsList) -> list:
    import capo_lex_models_v2.types.new_custom_vocabulary_item

    out: list = []
    for item in value:
        out.append(
            capo_lex_models_v2.types.new_custom_vocabulary_item._serialize_json(item)
        )
    return out
