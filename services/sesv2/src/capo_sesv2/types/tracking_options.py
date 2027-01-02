"""Generated from Smithy shape ``com.amazonaws.sesv2#TrackingOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.custom_redirect_domain
    import capo_sesv2.types.https_policy
    import capo_sesv2.types.message_threading


class TrackingOptions(TypedDict, closed=True):
    custom_redirect_domain: (
        "capo_sesv2.types.custom_redirect_domain.CustomRedirectDomain"
    )
    """<p>The domain to use for tracking open and click events. This value is optional when you specify <code>MessageThreading</code>.</p>"""
    https_policy: NotRequired["capo_sesv2.types.https_policy.HttpsPolicy"]
    """<p>The https policy to use for tracking open and click events.</p>"""
    message_threading: NotRequired[
        "capo_sesv2.types.message_threading.MessageThreading"
    ]
    """<p>An object that defines the message threading options for emails that you send using the configuration set. When you enable message threading, Amazon SES API v2 adds a <code>Reply-To</code> header and an <code>X-SES-CONVERSATION-ID</code> header to each email. Replies from your recipients go to the Mail Manager rule set that you specify.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TrackingOptions) -> dict:
    out: dict = {}
    out["CustomRedirectDomain"] = value.get("custom_redirect_domain", "")
    if "https_policy" in value:
        import capo_sesv2.types.https_policy

        out["HttpsPolicy"] = capo_sesv2.types.https_policy._serialize_json(
            value["https_policy"]
        )
    if "message_threading" in value:
        import capo_sesv2.types.message_threading

        out["MessageThreading"] = capo_sesv2.types.message_threading._serialize_json(
            value["message_threading"]
        )
    return out


def _deserialize_json(data: dict) -> TrackingOptions:
    out: TrackingOptions = {}  # type: ignore[typeddict-item]
    if data.get("CustomRedirectDomain") is not None:
        out["custom_redirect_domain"] = data["CustomRedirectDomain"]
    else:
        out["custom_redirect_domain"] = ""
    if data.get("HttpsPolicy") is not None:
        import capo_sesv2.types.https_policy

        out["https_policy"] = capo_sesv2.types.https_policy._deserialize_json(
            data["HttpsPolicy"]
        )
    if data.get("MessageThreading") is not None:
        import capo_sesv2.types.message_threading

        out["message_threading"] = capo_sesv2.types.message_threading._deserialize_json(
            data["MessageThreading"]
        )
    return out
