"""Generated from Smithy shape ``com.amazonaws.context#AuthorizationRequired``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.authorization_message
    import capo_context.types.authorization_url


class AuthorizationRequired(TypedDict, closed=True):
    authorization_url: "capo_context.types.authorization_url.AuthorizationUrl"
    """<p>The URL the end user opens to consent. Single-use and bound to the caller's identity.</p>"""
    message: NotRequired[
        "capo_context.types.authorization_message.AuthorizationMessage"
    ]
    """<p>A short, user-facing explanation of what is being authorized.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AuthorizationRequired) -> dict:
    out: dict = {}
    out["authorizationUrl"] = value["authorization_url"]
    if "message" in value:
        out["message"] = value["message"]
    return out


def deserialize_cbor(data: dict) -> AuthorizationRequired:
    out: AuthorizationRequired = {}  # type: ignore[typeddict-item]
    if data.get("authorizationUrl") is not None:
        out["authorization_url"] = data["authorizationUrl"]
    else:
        out["authorization_url"] = ""
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


def redact_sensitive(value: AuthorizationRequired) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "authorization_url" in value:
        out["authorization_url"] = "*** Sensitive Data Redacted ***"
    return out
