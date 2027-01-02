"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#TagKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.tag_key

TagKeyList: TypeAlias = list["capo_lex_model_building_service.types.tag_key.TagKey"]


# --- restJson1 ser/de ---
def _serialize_json(value: TagKeyList) -> list:
    return list(value)
