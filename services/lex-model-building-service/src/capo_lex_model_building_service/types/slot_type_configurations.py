"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#SlotTypeConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.slot_type_configuration

SlotTypeConfigurations: TypeAlias = list[
    "capo_lex_model_building_service.types.slot_type_configuration.SlotTypeConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SlotTypeConfigurations) -> list:
    import capo_lex_model_building_service.types.slot_type_configuration

    out: list = []
    for item in value:
        out.append(
            capo_lex_model_building_service.types.slot_type_configuration._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> SlotTypeConfigurations:
    import capo_lex_model_building_service.types.slot_type_configuration

    out: SlotTypeConfigurations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_model_building_service.types.slot_type_configuration._deserialize_json(
                item
            )
        )
    return out
