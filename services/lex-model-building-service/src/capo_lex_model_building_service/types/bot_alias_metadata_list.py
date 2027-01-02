"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#BotAliasMetadataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.bot_alias_metadata

BotAliasMetadataList: TypeAlias = list[
    "capo_lex_model_building_service.types.bot_alias_metadata.BotAliasMetadata"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BotAliasMetadataList:
    import capo_lex_model_building_service.types.bot_alias_metadata

    out: BotAliasMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_model_building_service.types.bot_alias_metadata._deserialize_json(
                item
            )
        )
    return out
