"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#CustomVocabularyItems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.custom_vocabulary_item

CustomVocabularyItems: TypeAlias = list[
    "capo_lex_models_v2.types.custom_vocabulary_item.CustomVocabularyItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CustomVocabularyItems:
    import capo_lex_models_v2.types.custom_vocabulary_item

    out: CustomVocabularyItems = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_models_v2.types.custom_vocabulary_item._deserialize_json(item)
        )
    return out
