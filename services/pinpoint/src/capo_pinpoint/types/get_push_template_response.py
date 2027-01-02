"""Generated from Smithy shape ``com.amazonaws.pinpoint#GetPushTemplateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.push_notification_template_response


class GetPushTemplateResponse(TypedDict, closed=True):
    push_notification_template_response: NotRequired[
        "capo_pinpoint.types.push_notification_template_response.PushNotificationTemplateResponse"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetPushTemplateResponse:
    out: GetPushTemplateResponse = {}  # type: ignore[typeddict-item]
    if data.get("PushNotificationTemplateResponse") is not None:
        import capo_pinpoint.types.push_notification_template_response

        out["push_notification_template_response"] = (
            capo_pinpoint.types.push_notification_template_response._deserialize_json(
                data["PushNotificationTemplateResponse"]
            )
        )
    return out
