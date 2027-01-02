"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#TagList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.tag

TagList: TypeAlias = list["capo_lex_model_building_service.types.tag.Tag"]


# --- restJson1 ser/de ---
def _serialize_json(value: TagList) -> list:
    import capo_lex_model_building_service.types.tag

    out: list = []
    for item in value:
        out.append(capo_lex_model_building_service.types.tag._serialize_json(item))
    return out


def _deserialize_json(data: list) -> TagList:
    import capo_lex_model_building_service.types.tag

    out: TagList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lex_model_building_service.types.tag._deserialize_json(item))
    return out
