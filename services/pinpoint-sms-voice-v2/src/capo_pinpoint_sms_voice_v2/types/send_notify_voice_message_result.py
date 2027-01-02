"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#SendNotifyVoiceMessageResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.notify_template_id


class SendNotifyVoiceMessageResult(TypedDict, closed=True):
    message_id: NotRequired["str"]
    """<p>The unique identifier for the message.</p>"""
    template_id: NotRequired[
        "capo_pinpoint_sms_voice_v2.types.notify_template_id.NotifyTemplateId"
    ]
    """<p>The unique identifier of the template used for the message.</p>"""
    resolved_message_body: NotRequired["str"]
    """<p>The message body after template variable substitution has been applied.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> SendNotifyVoiceMessageResult:
    out: SendNotifyVoiceMessageResult = {}  # type: ignore[typeddict-item]
    if data.get("MessageId") is not None:
        out["message_id"] = data["MessageId"]
    if data.get("TemplateId") is not None:
        out["template_id"] = data["TemplateId"]
    if data.get("ResolvedMessageBody") is not None:
        out["resolved_message_body"] = data["ResolvedMessageBody"]
    return out
