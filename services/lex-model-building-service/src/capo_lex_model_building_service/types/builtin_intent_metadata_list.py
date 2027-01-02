"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#BuiltinIntentMetadataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.builtin_intent_metadata

BuiltinIntentMetadataList: TypeAlias = list[
    "capo_lex_model_building_service.types.builtin_intent_metadata.BuiltinIntentMetadata"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BuiltinIntentMetadataList:
    import capo_lex_model_building_service.types.builtin_intent_metadata

    out: BuiltinIntentMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_model_building_service.types.builtin_intent_metadata._deserialize_json(
                item
            )
        )
    return out
