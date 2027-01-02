"""Generated from Smithy shape ``com.amazonaws.socialmessaging#CreateWhatsAppMessageTemplateInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_socialmessaging.types.linked_whats_app_business_account_id
    import capo_socialmessaging.types.meta_template_definition


class CreateWhatsAppMessageTemplateInput(TypedDict, closed=True):
    template_definition: (
        "capo_socialmessaging.types.meta_template_definition.MetaTemplateDefinition"
    )
    """<p>The complete template definition as a JSON blob.</p>"""
    id: "capo_socialmessaging.types.linked_whats_app_business_account_id.LinkedWhatsAppBusinessAccountId"
    """<p>The ID of the WhatsApp Business Account to associate with this template.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateWhatsAppMessageTemplateInput) -> dict:
    out: dict = {}
    import capo_socialmessaging.types.meta_template_definition

    out["templateDefinition"] = (
        capo_socialmessaging.types.meta_template_definition._serialize_json(
            value["template_definition"]
        )
    )
    out["id"] = value["id"]
    return out
