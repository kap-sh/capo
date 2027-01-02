"""Generated from Smithy shape ``com.amazonaws.pinpoint#CreateEmailTemplateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__string
    import capo_pinpoint.types.email_template_request


class CreateEmailTemplateRequest(TypedDict, closed=True):
    email_template_request: NotRequired[
        "capo_pinpoint.types.email_template_request.EmailTemplateRequest"
    ]
    template_name: "capo_pinpoint.types.__string.__string"
    """<p>The name of the message template. A template name must start with an alphanumeric character and can contain a maximum of 128 characters. The characters can be alphanumeric characters, underscores (_), or hyphens (-). Template names are case sensitive.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateEmailTemplateRequest) -> dict:
    out: dict = {}
    if "email_template_request" in value:
        import capo_pinpoint.types.email_template_request

        out["EmailTemplateRequest"] = (
            capo_pinpoint.types.email_template_request._serialize_json(
                value["email_template_request"]
            )
        )
    return out
