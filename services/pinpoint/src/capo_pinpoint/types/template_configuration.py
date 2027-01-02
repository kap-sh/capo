"""Generated from Smithy shape ``com.amazonaws.pinpoint#TemplateConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.template


class TemplateConfiguration(TypedDict, closed=True):
    email_template: NotRequired["capo_pinpoint.types.template.Template"]
    """<p>The email template to use for the message.</p>"""
    push_template: NotRequired["capo_pinpoint.types.template.Template"]
    """<p>The push notification template to use for the message.</p>"""
    sms_template: NotRequired["capo_pinpoint.types.template.Template"]
    """<p>The SMS template to use for the message.</p>"""
    voice_template: NotRequired["capo_pinpoint.types.template.Template"]
    """<p>The voice template to use for the message. This object isn't supported for campaigns.</p>"""
    in_app_template: NotRequired["capo_pinpoint.types.template.Template"]
    """<p>The InApp template to use for the message. The InApp template object is not supported for SendMessages.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TemplateConfiguration) -> dict:
    out: dict = {}
    if "email_template" in value:
        import capo_pinpoint.types.template

        out["EmailTemplate"] = capo_pinpoint.types.template._serialize_json(
            value["email_template"]
        )
    if "push_template" in value:
        import capo_pinpoint.types.template

        out["PushTemplate"] = capo_pinpoint.types.template._serialize_json(
            value["push_template"]
        )
    if "sms_template" in value:
        import capo_pinpoint.types.template

        out["SMSTemplate"] = capo_pinpoint.types.template._serialize_json(
            value["sms_template"]
        )
    if "voice_template" in value:
        import capo_pinpoint.types.template

        out["VoiceTemplate"] = capo_pinpoint.types.template._serialize_json(
            value["voice_template"]
        )
    if "in_app_template" in value:
        import capo_pinpoint.types.template

        out["InAppTemplate"] = capo_pinpoint.types.template._serialize_json(
            value["in_app_template"]
        )
    return out


def _deserialize_json(data: dict) -> TemplateConfiguration:
    out: TemplateConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("EmailTemplate") is not None:
        import capo_pinpoint.types.template

        out["email_template"] = capo_pinpoint.types.template._deserialize_json(
            data["EmailTemplate"]
        )
    if data.get("PushTemplate") is not None:
        import capo_pinpoint.types.template

        out["push_template"] = capo_pinpoint.types.template._deserialize_json(
            data["PushTemplate"]
        )
    if data.get("SMSTemplate") is not None:
        import capo_pinpoint.types.template

        out["sms_template"] = capo_pinpoint.types.template._deserialize_json(
            data["SMSTemplate"]
        )
    if data.get("VoiceTemplate") is not None:
        import capo_pinpoint.types.template

        out["voice_template"] = capo_pinpoint.types.template._deserialize_json(
            data["VoiceTemplate"]
        )
    if data.get("InAppTemplate") is not None:
        import capo_pinpoint.types.template

        out["in_app_template"] = capo_pinpoint.types.template._deserialize_json(
            data["InAppTemplate"]
        )
    return out
