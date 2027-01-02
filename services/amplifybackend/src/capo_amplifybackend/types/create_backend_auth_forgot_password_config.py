"""Generated from Smithy shape ``com.amazonaws.amplifybackend#CreateBackendAuthForgotPasswordConfig``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifybackend.types.delivery_method
    import capo_amplifybackend.types.email_settings
    import capo_amplifybackend.types.sms_settings


class CreateBackendAuthForgotPasswordConfig(TypedDict, closed=True):
    delivery_method: NotRequired[
        "capo_amplifybackend.types.delivery_method.DeliveryMethod"
    ]
    """<p><b>(DEPRECATED)</b> Describes which mode to use (either SMS or email) to deliver messages to app users who want to recover their password.</p>"""
    email_settings: NotRequired[
        "capo_amplifybackend.types.email_settings.EmailSettings"
    ]
    """<p><b>(DEPRECATED)</b> The configuration for the email sent when an app user forgets their password.</p>"""
    sms_settings: NotRequired["capo_amplifybackend.types.sms_settings.SmsSettings"]
    """<p><b>(DEPRECATED)</b> The configuration for the SMS message sent when an app user forgets their password.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateBackendAuthForgotPasswordConfig) -> dict:
    out: dict = {}
    if "delivery_method" in value:
        import capo_amplifybackend.types.delivery_method

        out["deliveryMethod"] = (
            capo_amplifybackend.types.delivery_method._serialize_json(
                value["delivery_method"]
            )
        )
    if "email_settings" in value:
        import capo_amplifybackend.types.email_settings

        out["emailSettings"] = capo_amplifybackend.types.email_settings._serialize_json(
            value["email_settings"]
        )
    if "sms_settings" in value:
        import capo_amplifybackend.types.sms_settings

        out["smsSettings"] = capo_amplifybackend.types.sms_settings._serialize_json(
            value["sms_settings"]
        )
    return out


def _deserialize_json(data: dict) -> CreateBackendAuthForgotPasswordConfig:
    out: CreateBackendAuthForgotPasswordConfig = {}  # type: ignore[typeddict-item]
    if data.get("deliveryMethod") is not None:
        import capo_amplifybackend.types.delivery_method

        out["delivery_method"] = (
            capo_amplifybackend.types.delivery_method._deserialize_json(
                data["deliveryMethod"]
            )
        )
    if data.get("emailSettings") is not None:
        import capo_amplifybackend.types.email_settings

        out["email_settings"] = (
            capo_amplifybackend.types.email_settings._deserialize_json(
                data["emailSettings"]
            )
        )
    if data.get("smsSettings") is not None:
        import capo_amplifybackend.types.sms_settings

        out["sms_settings"] = capo_amplifybackend.types.sms_settings._deserialize_json(
            data["smsSettings"]
        )
    return out


def _redact_sensitive(value: CreateBackendAuthForgotPasswordConfig) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "email_settings" in value:
        out["email_settings"] = "*** Sensitive Data Redacted ***"
    if "sms_settings" in value:
        out["sms_settings"] = "*** Sensitive Data Redacted ***"
    return out
