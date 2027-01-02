"""Generated from Smithy shape ``com.amazonaws.polly#LanguageCodeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_polly.types.language_code

LanguageCodeList: TypeAlias = list["capo_polly.types.language_code.LanguageCode"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LanguageCodeList:
    import capo_polly.types.language_code

    out: LanguageCodeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_polly.types.language_code._deserialize_json(item))
    return out
