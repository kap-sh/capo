"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#LocaleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.locale

LocaleList: TypeAlias = list["capo_lex_model_building_service.types.locale.Locale"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LocaleList:
    import capo_lex_model_building_service.types.locale

    out: LocaleList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lex_model_building_service.types.locale._deserialize_json(item))
    return out
