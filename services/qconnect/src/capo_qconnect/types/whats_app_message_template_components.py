"""Generated from Smithy shape ``com.amazonaws.qconnect#WhatsAppMessageTemplateComponents``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qconnect.types.whats_app_message_template_component

WhatsAppMessageTemplateComponents: TypeAlias = list[
    "capo_qconnect.types.whats_app_message_template_component.WhatsAppMessageTemplateComponent"
]


# --- restJson1 ser/de ---
def _serialize_json(value: WhatsAppMessageTemplateComponents) -> list:
    return list(value)


def _deserialize_json(data: list) -> WhatsAppMessageTemplateComponents:
    return [item for item in data if item is not None]
