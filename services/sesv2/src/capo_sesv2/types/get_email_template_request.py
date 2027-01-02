"""Generated from Smithy shape ``com.amazonaws.sesv2#GetEmailTemplateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.email_template_name


class GetEmailTemplateRequest(TypedDict, closed=True):
    template_name: "capo_sesv2.types.email_template_name.EmailTemplateName"
    """<p>The name of the template.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetEmailTemplateRequest) -> dict:
    out: dict = {}
    return out
