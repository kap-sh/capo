"""Generated from Smithy shape ``com.amazonaws.workdocs#TextLocaleTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workdocs.types.language_code_type

TextLocaleTypeList: TypeAlias = list[
    "capo_workdocs.types.language_code_type.LanguageCodeType"
]


# --- restJson1 ser/de ---
def _serialize_json(value: TextLocaleTypeList) -> list:
    import capo_workdocs.types.language_code_type

    out: list = []
    for item in value:
        out.append(capo_workdocs.types.language_code_type._serialize_json(item))
    return out
