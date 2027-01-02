"""Generated from Smithy shape ``com.amazonaws.pinpoint#GetSmsTemplateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.sms_template_response


class GetSmsTemplateResponse(TypedDict, closed=True):
    sms_template_response: NotRequired[
        "capo_pinpoint.types.sms_template_response.SMSTemplateResponse"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetSmsTemplateResponse:
    out: GetSmsTemplateResponse = {}  # type: ignore[typeddict-item]
    if data.get("SMSTemplateResponse") is not None:
        import capo_pinpoint.types.sms_template_response

        out["sms_template_response"] = (
            capo_pinpoint.types.sms_template_response._deserialize_json(
                data["SMSTemplateResponse"]
            )
        )
    return out
