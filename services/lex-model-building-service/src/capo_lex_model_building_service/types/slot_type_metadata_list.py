"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#SlotTypeMetadataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.slot_type_metadata

SlotTypeMetadataList: TypeAlias = list[
    "capo_lex_model_building_service.types.slot_type_metadata.SlotTypeMetadata"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SlotTypeMetadataList:
    import capo_lex_model_building_service.types.slot_type_metadata

    out: SlotTypeMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_model_building_service.types.slot_type_metadata._deserialize_json(
                item
            )
        )
    return out
