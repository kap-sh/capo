"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#BotMetadataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.bot_metadata

BotMetadataList: TypeAlias = list[
    "capo_lex_model_building_service.types.bot_metadata.BotMetadata"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BotMetadataList:
    import capo_lex_model_building_service.types.bot_metadata

    out: BotMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_model_building_service.types.bot_metadata._deserialize_json(item)
        )
    return out
