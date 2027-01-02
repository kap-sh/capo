"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#MessageGroupsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.message_group

MessageGroupsList: TypeAlias = list[
    "capo_lex_models_v2.types.message_group.MessageGroup"
]


# --- restJson1 ser/de ---
def _serialize_json(value: MessageGroupsList) -> list:
    import capo_lex_models_v2.types.message_group

    out: list = []
    for item in value:
        out.append(capo_lex_models_v2.types.message_group._serialize_json(item))
    return out


def _deserialize_json(data: list) -> MessageGroupsList:
    import capo_lex_models_v2.types.message_group

    out: MessageGroupsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lex_models_v2.types.message_group._deserialize_json(item))
    return out
