"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#EnumerationValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.enumeration_value

EnumerationValues: TypeAlias = list[
    "capo_lex_model_building_service.types.enumeration_value.EnumerationValue"
]


# --- restJson1 ser/de ---
def _serialize_json(value: EnumerationValues) -> list:
    import capo_lex_model_building_service.types.enumeration_value

    out: list = []
    for item in value:
        out.append(
            capo_lex_model_building_service.types.enumeration_value._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> EnumerationValues:
    import capo_lex_model_building_service.types.enumeration_value

    out: EnumerationValues = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_model_building_service.types.enumeration_value._deserialize_json(
                item
            )
        )
    return out
