"""Generated from Smithy shape ``com.amazonaws.qconnect#MessageTemplateAttributeTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qconnect.types.message_template_attribute_type

MessageTemplateAttributeTypeList: TypeAlias = list[
    "capo_qconnect.types.message_template_attribute_type.MessageTemplateAttributeType"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MessageTemplateAttributeTypeList:
    return [item for item in data if item is not None]
