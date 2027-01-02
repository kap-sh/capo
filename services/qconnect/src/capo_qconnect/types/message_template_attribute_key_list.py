"""Generated from Smithy shape ``com.amazonaws.qconnect#MessageTemplateAttributeKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qconnect.types.message_template_attribute_key

MessageTemplateAttributeKeyList: TypeAlias = list[
    "capo_qconnect.types.message_template_attribute_key.MessageTemplateAttributeKey"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MessageTemplateAttributeKeyList:
    return [item for item in data if item is not None]
