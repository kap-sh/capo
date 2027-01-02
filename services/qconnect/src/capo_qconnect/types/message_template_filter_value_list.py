"""Generated from Smithy shape ``com.amazonaws.qconnect#MessageTemplateFilterValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qconnect.types.message_template_filter_value

MessageTemplateFilterValueList: TypeAlias = list[
    "capo_qconnect.types.message_template_filter_value.MessageTemplateFilterValue"
]


# --- restJson1 ser/de ---
def _serialize_json(value: MessageTemplateFilterValueList) -> list:
    return list(value)
