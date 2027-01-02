"""Generated from Smithy shape ``com.amazonaws.chatbot#CustomActionAttachmentCriteriaList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_chatbot.types.custom_action_attachment_criteria

CustomActionAttachmentCriteriaList: TypeAlias = list[
    "capo_chatbot.types.custom_action_attachment_criteria.CustomActionAttachmentCriteria"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CustomActionAttachmentCriteriaList) -> list:
    import capo_chatbot.types.custom_action_attachment_criteria

    out: list = []
    for item in value:
        out.append(
            capo_chatbot.types.custom_action_attachment_criteria._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> CustomActionAttachmentCriteriaList:
    import capo_chatbot.types.custom_action_attachment_criteria

    out: CustomActionAttachmentCriteriaList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_chatbot.types.custom_action_attachment_criteria._deserialize_json(item)
        )
    return out
