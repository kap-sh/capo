"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#WebhookBasicHttpAuthConfiguration``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eventbridgev2.types.webhook_secret_value
    import capo_eventbridgev2.types.webhook_username


class WebhookBasicHttpAuthConfiguration(TypedDict, closed=True):
    username: NotRequired["capo_eventbridgev2.types.webhook_username.WebhookUsername"]
    """<p>The username.</p>"""
    password: NotRequired[
        "capo_eventbridgev2.types.webhook_secret_value.WebhookSecretValue"
    ]
    """<p>The password.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: WebhookBasicHttpAuthConfiguration) -> dict:
    out: dict = {}
    if "username" in value:
        out["Username"] = value["username"]
    if "password" in value:
        out["Password"] = value["password"]
    return out


def _deserialize_cbor(data: dict) -> WebhookBasicHttpAuthConfiguration:
    out: WebhookBasicHttpAuthConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("Username") is not None:
        out["username"] = data["Username"]
    if data.get("Password") is not None:
        out["password"] = data["Password"]
    return out


def _redact_sensitive(value: WebhookBasicHttpAuthConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "password" in value:
        out["password"] = "*** Sensitive Data Redacted ***"
    return out
