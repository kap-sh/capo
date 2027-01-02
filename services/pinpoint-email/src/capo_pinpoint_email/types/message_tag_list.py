"""Generated from Smithy shape ``com.amazonaws.pinpointemail#MessageTagList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_email.types.message_tag

MessageTagList: TypeAlias = list["capo_pinpoint_email.types.message_tag.MessageTag"]


# --- restJson1 ser/de ---
def _serialize_json(value: MessageTagList) -> list:
    import capo_pinpoint_email.types.message_tag

    out: list = []
    for item in value:
        out.append(capo_pinpoint_email.types.message_tag._serialize_json(item))
    return out
