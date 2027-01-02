"""Generated from Smithy shape ``com.amazonaws.pinpoint#GetEmailTemplateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.email_template_response


class GetEmailTemplateResponse(TypedDict, closed=True):
    email_template_response: NotRequired[
        "capo_pinpoint.types.email_template_response.EmailTemplateResponse"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetEmailTemplateResponse:
    out: GetEmailTemplateResponse = {}  # type: ignore[typeddict-item]
    if data.get("EmailTemplateResponse") is not None:
        import capo_pinpoint.types.email_template_response

        out["email_template_response"] = (
            capo_pinpoint.types.email_template_response._deserialize_json(
                data["EmailTemplateResponse"]
            )
        )
    return out
