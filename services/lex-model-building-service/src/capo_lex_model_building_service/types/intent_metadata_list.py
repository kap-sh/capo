"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#IntentMetadataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.intent_metadata

IntentMetadataList: TypeAlias = list[
    "capo_lex_model_building_service.types.intent_metadata.IntentMetadata"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IntentMetadataList:
    import capo_lex_model_building_service.types.intent_metadata

    out: IntentMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_model_building_service.types.intent_metadata._deserialize_json(
                item
            )
        )
    return out
