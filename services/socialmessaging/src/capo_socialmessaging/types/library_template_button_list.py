"""Generated from Smithy shape ``com.amazonaws.socialmessaging#LibraryTemplateButtonList``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_socialmessaging.types.button_type
    import capo_socialmessaging.types.meta_text
    import capo_socialmessaging.types.meta_url
    import capo_socialmessaging.types.otp_type
    import capo_socialmessaging.types.phone_number
    import capo_socialmessaging.types.supported_apps
    import capo_socialmessaging.types.zero_tap_terms_accepted


class LibraryTemplateButtonList(TypedDict, closed=True):
    type: NotRequired["capo_socialmessaging.types.button_type.ButtonType"]
    """<p>The type of button (for example, QUICK_REPLY, CALL, or URL).</p>"""
    text: NotRequired["capo_socialmessaging.types.meta_text.MetaText"]
    """<p>The text displayed on the button (maximum 40 characters).</p>"""
    phone_number: NotRequired["capo_socialmessaging.types.phone_number.PhoneNumber"]
    """<p>The phone number in E.164 format for CALL-type buttons.</p>"""
    url: NotRequired["capo_socialmessaging.types.meta_url.MetaUrl"]
    """<p>The URL for URL-type buttons.</p>"""
    otp_type: NotRequired["capo_socialmessaging.types.otp_type.OtpType"]
    """<p>The type of one-time password for OTP buttons.</p>"""
    zero_tap_terms_accepted: NotRequired[
        "capo_socialmessaging.types.zero_tap_terms_accepted.ZeroTapTermsAccepted"
    ]
    """<p>When true, indicates acceptance of zero-tap terms for the button.</p>"""
    supported_apps: NotRequired[
        "capo_socialmessaging.types.supported_apps.SupportedApps"
    ]
    """<p>List of supported applications for this button type.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LibraryTemplateButtonList:
    out: LibraryTemplateButtonList = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        out["type"] = data["type"]
    if data.get("text") is not None:
        out["text"] = data["text"]
    if data.get("phoneNumber") is not None:
        out["phone_number"] = data["phoneNumber"]
    if data.get("url") is not None:
        out["url"] = data["url"]
    if data.get("otpType") is not None:
        out["otp_type"] = data["otpType"]
    if data.get("zeroTapTermsAccepted") is not None:
        out["zero_tap_terms_accepted"] = data["zeroTapTermsAccepted"]
    if data.get("supportedApps") is not None:
        import capo_socialmessaging.types.supported_apps

        out["supported_apps"] = (
            capo_socialmessaging.types.supported_apps._deserialize_json(
                data["supportedApps"]
            )
        )
    return out
