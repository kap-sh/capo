"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#OutputContextList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.output_context

OutputContextList: TypeAlias = list[
    "capo_lex_model_building_service.types.output_context.OutputContext"
]


# --- restJson1 ser/de ---
def _serialize_json(value: OutputContextList) -> list:
    import capo_lex_model_building_service.types.output_context

    out: list = []
    for item in value:
        out.append(
            capo_lex_model_building_service.types.output_context._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> OutputContextList:
    import capo_lex_model_building_service.types.output_context

    out: OutputContextList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_model_building_service.types.output_context._deserialize_json(item)
        )
    return out
