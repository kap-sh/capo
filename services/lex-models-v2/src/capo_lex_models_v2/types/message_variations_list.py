"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#MessageVariationsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.message

MessageVariationsList: TypeAlias = list["capo_lex_models_v2.types.message.Message"]


# --- restJson1 ser/de ---
def _serialize_json(value: MessageVariationsList) -> list:
    import capo_lex_models_v2.types.message

    out: list = []
    for item in value:
        out.append(capo_lex_models_v2.types.message._serialize_json(item))
    return out


def _deserialize_json(data: list) -> MessageVariationsList:
    import capo_lex_models_v2.types.message

    out: MessageVariationsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lex_models_v2.types.message._deserialize_json(item))
    return out
