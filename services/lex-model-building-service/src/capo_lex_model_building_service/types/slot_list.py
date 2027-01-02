"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#SlotList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.slot

SlotList: TypeAlias = list["capo_lex_model_building_service.types.slot.Slot"]


# --- restJson1 ser/de ---
def _serialize_json(value: SlotList) -> list:
    import capo_lex_model_building_service.types.slot

    out: list = []
    for item in value:
        out.append(capo_lex_model_building_service.types.slot._serialize_json(item))
    return out


def _deserialize_json(data: list) -> SlotList:
    import capo_lex_model_building_service.types.slot

    out: SlotList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lex_model_building_service.types.slot._deserialize_json(item))
    return out
