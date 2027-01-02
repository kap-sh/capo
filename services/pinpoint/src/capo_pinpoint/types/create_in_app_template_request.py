"""Generated from Smithy shape ``com.amazonaws.pinpoint#CreateInAppTemplateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__string
    import capo_pinpoint.types.in_app_template_request


class CreateInAppTemplateRequest(TypedDict, closed=True):
    in_app_template_request: NotRequired[
        "capo_pinpoint.types.in_app_template_request.InAppTemplateRequest"
    ]
    template_name: "capo_pinpoint.types.__string.__string"
    """<p>The name of the message template. A template name must start with an alphanumeric character and can contain a maximum of 128 characters. The characters can be alphanumeric characters, underscores (_), or hyphens (-). Template names are case sensitive.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateInAppTemplateRequest) -> dict:
    out: dict = {}
    if "in_app_template_request" in value:
        import capo_pinpoint.types.in_app_template_request

        out["InAppTemplateRequest"] = (
            capo_pinpoint.types.in_app_template_request._serialize_json(
                value["in_app_template_request"]
            )
        )
    return out
