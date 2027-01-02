"""Generated from Smithy shape ``com.amazonaws.socialmessaging#CreateWhatsAppMessageTemplateFromLibraryInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_socialmessaging.types.linked_whats_app_business_account_id
    import capo_socialmessaging.types.meta_library_template


class CreateWhatsAppMessageTemplateFromLibraryInput(TypedDict, closed=True):
    meta_library_template: (
        "capo_socialmessaging.types.meta_library_template.MetaLibraryTemplate"
    )
    """<p>The template configuration from Meta's library, including customizations for buttons and body text.</p>"""
    id: "capo_socialmessaging.types.linked_whats_app_business_account_id.LinkedWhatsAppBusinessAccountId"
    """<p>The ID of the WhatsApp Business Account to associate with this template.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateWhatsAppMessageTemplateFromLibraryInput) -> dict:
    out: dict = {}
    import capo_socialmessaging.types.meta_library_template

    out["metaLibraryTemplate"] = (
        capo_socialmessaging.types.meta_library_template._serialize_json(
            value["meta_library_template"]
        )
    )
    out["id"] = value["id"]
    return out
