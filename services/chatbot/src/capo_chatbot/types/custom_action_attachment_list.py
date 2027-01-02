"""Generated from Smithy shape ``com.amazonaws.chatbot#CustomActionAttachmentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_chatbot.types.custom_action_attachment

CustomActionAttachmentList: TypeAlias = list[
    "capo_chatbot.types.custom_action_attachment.CustomActionAttachment"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CustomActionAttachmentList) -> list:
    import capo_chatbot.types.custom_action_attachment

    out: list = []
    for item in value:
        out.append(capo_chatbot.types.custom_action_attachment._serialize_json(item))
    return out


def _deserialize_json(data: list) -> CustomActionAttachmentList:
    import capo_chatbot.types.custom_action_attachment

    out: CustomActionAttachmentList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_chatbot.types.custom_action_attachment._deserialize_json(item))
    return out
