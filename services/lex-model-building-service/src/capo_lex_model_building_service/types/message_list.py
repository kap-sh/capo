"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#MessageList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.message

MessageList: TypeAlias = list["capo_lex_model_building_service.types.message.Message"]


# --- restJson1 ser/de ---
def _serialize_json(value: MessageList) -> list:
    import capo_lex_model_building_service.types.message

    out: list = []
    for item in value:
        out.append(capo_lex_model_building_service.types.message._serialize_json(item))
    return out


def _deserialize_json(data: list) -> MessageList:
    import capo_lex_model_building_service.types.message

    out: MessageList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_model_building_service.types.message._deserialize_json(item)
        )
    return out
