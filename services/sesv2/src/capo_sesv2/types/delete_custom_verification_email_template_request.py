"""Generated from Smithy shape ``com.amazonaws.sesv2#DeleteCustomVerificationEmailTemplateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.email_template_name


class DeleteCustomVerificationEmailTemplateRequest(TypedDict, closed=True):
    template_name: "capo_sesv2.types.email_template_name.EmailTemplateName"
    """<p>The name of the custom verification email template that you want to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteCustomVerificationEmailTemplateRequest) -> dict:
    out: dict = {}
    return out
