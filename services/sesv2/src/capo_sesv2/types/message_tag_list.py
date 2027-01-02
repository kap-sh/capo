"""Generated from Smithy shape ``com.amazonaws.sesv2#MessageTagList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.message_tag

MessageTagList: TypeAlias = list["capo_sesv2.types.message_tag.MessageTag"]


# --- restJson1 ser/de ---
def _serialize_json(value: MessageTagList) -> list:
    import capo_sesv2.types.message_tag

    out: list = []
    for item in value:
        out.append(capo_sesv2.types.message_tag._serialize_json(item))
    return out


def _deserialize_json(data: list) -> MessageTagList:
    import capo_sesv2.types.message_tag

    out: MessageTagList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sesv2.types.message_tag._deserialize_json(item))
    return out
