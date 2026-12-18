"""Generated from Smithy shape ``com.amazonaws.socialmessaging#GetWhatsAppMessageTemplateInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_socialmessaging.types.linked_whats_app_business_account_id
    import capo_socialmessaging.types.meta_template_id
    import capo_socialmessaging.types.meta_template_language
    import capo_socialmessaging.types.meta_template_name


class GetWhatsAppMessageTemplateInput(TypedDict, closed=True):
    meta_template_id: NotRequired[
        "capo_socialmessaging.types.meta_template_id.MetaTemplateId"
    ]
    """<p>The numeric ID of the template assigned by Meta.</p>"""
    id: "capo_socialmessaging.types.linked_whats_app_business_account_id.LinkedWhatsAppBusinessAccountId"
    """<p>The ID of the WhatsApp Business Account associated with this template.</p>"""
    template_name: NotRequired[
        "capo_socialmessaging.types.meta_template_name.MetaTemplateName"
    ]
    """<p>The name of the message template. Use together with <code>templateLanguageCode</code> as an alternative to <code>metaTemplateId</code> to identify a template.</p>"""
    template_language_code: NotRequired[
        "capo_socialmessaging.types.meta_template_language.MetaTemplateLanguage"
    ]
    """<p>The language code of the message template (for example, <code>en</code> or <code>en_US</code>). Use together with <code>templateName</code> as an alternative to <code>metaTemplateId</code> to identify a template.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetWhatsAppMessageTemplateInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetWhatsAppMessageTemplateInput:
    out: GetWhatsAppMessageTemplateInput = {}  # type: ignore[typeddict-item]
    if data.get("metaTemplateId") is not None:
        out["meta_template_id"] = data["metaTemplateId"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("templateName") is not None:
        out["template_name"] = data["templateName"]
    if data.get("templateLanguageCode") is not None:
        out["template_language_code"] = data["templateLanguageCode"]
    return out
