"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#InputContextList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.input_context

InputContextList: TypeAlias = list[
    "capo_lex_model_building_service.types.input_context.InputContext"
]


# --- restJson1 ser/de ---
def _serialize_json(value: InputContextList) -> list:
    import capo_lex_model_building_service.types.input_context

    out: list = []
    for item in value:
        out.append(
            capo_lex_model_building_service.types.input_context._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> InputContextList:
    import capo_lex_model_building_service.types.input_context

    out: InputContextList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_model_building_service.types.input_context._deserialize_json(item)
        )
    return out
