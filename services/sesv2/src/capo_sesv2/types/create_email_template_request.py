"""Generated from Smithy shape ``com.amazonaws.sesv2#CreateEmailTemplateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.email_template_content
    import capo_sesv2.types.email_template_name
    import capo_sesv2.types.tag_list


class CreateEmailTemplateRequest(TypedDict, closed=True):
    template_name: "capo_sesv2.types.email_template_name.EmailTemplateName"
    """<p>The name of the template.</p>"""
    template_content: "capo_sesv2.types.email_template_content.EmailTemplateContent"
    """<p>The content of the email template, composed of a subject line, an HTML part, and a text-only part.</p>"""
    tags: NotRequired["capo_sesv2.types.tag_list.TagList"]
    """<p>An array of objects that define the tags (keys and values) to associate with the email template.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateEmailTemplateRequest) -> dict:
    out: dict = {}
    out["TemplateName"] = value["template_name"]
    import capo_sesv2.types.email_template_content

    out["TemplateContent"] = capo_sesv2.types.email_template_content._serialize_json(
        value["template_content"]
    )
    if "tags" in value:
        import capo_sesv2.types.tag_list

        out["Tags"] = capo_sesv2.types.tag_list._serialize_json(value["tags"])
    return out
