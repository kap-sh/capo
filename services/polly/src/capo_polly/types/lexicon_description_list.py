"""Generated from Smithy shape ``com.amazonaws.polly#LexiconDescriptionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_polly.types.lexicon_description

LexiconDescriptionList: TypeAlias = list[
    "capo_polly.types.lexicon_description.LexiconDescription"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LexiconDescriptionList:
    import capo_polly.types.lexicon_description

    out: LexiconDescriptionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_polly.types.lexicon_description._deserialize_json(item))
    return out
