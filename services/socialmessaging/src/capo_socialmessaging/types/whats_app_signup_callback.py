"""Generated from Smithy shape ``com.amazonaws.socialmessaging#WhatsAppSignupCallback``."""

from typing_extensions import NotRequired, TypedDict


class WhatsAppSignupCallback(TypedDict, closed=True):
    access_token: "str"
    """<p>The access token for your WhatsApp Business Account. The <code>accessToken</code> value is provided by Meta.</p>"""
    callback_url: NotRequired["str"]
    """<p>The URL where WhatsApp will send callback notifications for this account.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: WhatsAppSignupCallback) -> dict:
    out: dict = {}
    out["accessToken"] = value["access_token"]
    if "callback_url" in value:
        out["callbackUrl"] = value["callback_url"]
    return out
