"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#DeleteCustomVocabularyItemsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.custom_vocabulary_entry_id

DeleteCustomVocabularyItemsList: TypeAlias = list[
    "capo_lex_models_v2.types.custom_vocabulary_entry_id.CustomVocabularyEntryId"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteCustomVocabularyItemsList) -> list:
    import capo_lex_models_v2.types.custom_vocabulary_entry_id

    out: list = []
    for item in value:
        out.append(
            capo_lex_models_v2.types.custom_vocabulary_entry_id._serialize_json(item)
        )
    return out
