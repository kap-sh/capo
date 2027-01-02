"""Generated from Smithy shape ``com.amazonaws.connect#DefaultVocabularyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.default_vocabulary

DefaultVocabularyList: TypeAlias = list[
    "capo_connect.types.default_vocabulary.DefaultVocabulary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DefaultVocabularyList:
    import capo_connect.types.default_vocabulary

    out: DefaultVocabularyList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.default_vocabulary._deserialize_json(item))
    return out
