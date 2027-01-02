"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#BuiltinSlotTypeMetadataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.builtin_slot_type_metadata

BuiltinSlotTypeMetadataList: TypeAlias = list[
    "capo_lex_model_building_service.types.builtin_slot_type_metadata.BuiltinSlotTypeMetadata"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BuiltinSlotTypeMetadataList:
    import capo_lex_model_building_service.types.builtin_slot_type_metadata

    out: BuiltinSlotTypeMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_model_building_service.types.builtin_slot_type_metadata._deserialize_json(
                item
            )
        )
    return out
