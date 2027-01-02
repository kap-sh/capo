"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#SlotDefaultValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.slot_default_value

SlotDefaultValueList: TypeAlias = list[
    "capo_lex_model_building_service.types.slot_default_value.SlotDefaultValue"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SlotDefaultValueList) -> list:
    import capo_lex_model_building_service.types.slot_default_value

    out: list = []
    for item in value:
        out.append(
            capo_lex_model_building_service.types.slot_default_value._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> SlotDefaultValueList:
    import capo_lex_model_building_service.types.slot_default_value

    out: SlotDefaultValueList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_model_building_service.types.slot_default_value._deserialize_json(
                item
            )
        )
    return out
