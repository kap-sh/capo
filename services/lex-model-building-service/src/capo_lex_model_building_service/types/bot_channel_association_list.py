"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#BotChannelAssociationList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.bot_channel_association

BotChannelAssociationList: TypeAlias = list[
    "capo_lex_model_building_service.types.bot_channel_association.BotChannelAssociation"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BotChannelAssociationList:
    import capo_lex_model_building_service.types.bot_channel_association

    out: BotChannelAssociationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_model_building_service.types.bot_channel_association._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: BotChannelAssociationList) -> list[Any]:
    import capo_lex_model_building_service.types.bot_channel_association

    return [
        capo_lex_model_building_service.types.bot_channel_association._redact_sensitive(
            item
        )
        for item in value
    ]
