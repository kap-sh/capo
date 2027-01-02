"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#ExchangeCodeForTokenRequestBody``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.sensitive_string


class ExchangeCodeForTokenRequestBody(TypedDict, closed=True):
    code: "capo_amplifyuibuilder.types.sensitive_string.SensitiveString"
    """<p>The access code to send in the request.</p>"""
    redirect_uri: "str"
    """<p>The location of the application that will receive the access code.</p>"""
    client_id: NotRequired[
        "capo_amplifyuibuilder.types.sensitive_string.SensitiveString"
    ]
    """<p>The ID of the client to request the token from.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ExchangeCodeForTokenRequestBody) -> dict:
    out: dict = {}
    out["code"] = value["code"]
    out["redirectUri"] = value["redirect_uri"]
    if "client_id" in value:
        out["clientId"] = value["client_id"]
    return out


def _redact_sensitive(value: ExchangeCodeForTokenRequestBody) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "code" in value:
        out["code"] = "*** Sensitive Data Redacted ***"
    if "client_id" in value:
        out["client_id"] = "*** Sensitive Data Redacted ***"
    return out
