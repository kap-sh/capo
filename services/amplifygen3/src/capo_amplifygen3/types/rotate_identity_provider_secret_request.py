"""Generated from Smithy shape ``com.amazonaws.amplifygen3#RotateIdentityProviderSecretRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.app_name
    import capo_amplifygen3.types.oidc_client_secret


class RotateIdentityProviderSecretRequest(TypedDict, closed=True):
    app_name: "capo_amplifygen3.types.app_name.AppName"
    """<p>The name of the app.</p>"""
    client_secret: "capo_amplifygen3.types.oidc_client_secret.OidcClientSecret"
    """<p>The new client secret for the identity provider.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: RotateIdentityProviderSecretRequest) -> dict:
    out: dict = {}
    out["ClientSecret"] = value["client_secret"]
    return out


def deserialize_json(data: dict) -> RotateIdentityProviderSecretRequest:
    out: RotateIdentityProviderSecretRequest = {}  # type: ignore[typeddict-item]
    if data.get("AppName") is not None:
        out["app_name"] = data["AppName"]
    else:
        out["app_name"] = ""
    if data.get("ClientSecret") is not None:
        out["client_secret"] = data["ClientSecret"]
    else:
        out["client_secret"] = ""
    return out


def redact_sensitive(value: RotateIdentityProviderSecretRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "client_secret" in value:
        out["client_secret"] = "*** Sensitive Data Redacted ***"
    return out
