"""Generated from Smithy shape ``com.amazonaws.amplifygen3#PutIdentityProviderConfigRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.app_name
    import capo_amplifygen3.types.client_token
    import capo_amplifygen3.types.identity_provider_config_request
    import capo_amplifygen3.types.identity_provider_name


class PutIdentityProviderConfigRequest(TypedDict, closed=True):
    app_name: "capo_amplifygen3.types.app_name.AppName"
    """<p>The name of the app.</p>"""
    identity_provider_name: (
        "capo_amplifygen3.types.identity_provider_name.IdentityProviderName"
    )
    """<p>The name of the identity provider.</p>"""
    identity_provider_config: "capo_amplifygen3.types.identity_provider_config_request.IdentityProviderConfigRequest"
    """<p>The identity provider configuration.</p>"""
    client_token: NotRequired["capo_amplifygen3.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PutIdentityProviderConfigRequest) -> dict:
    out: dict = {}
    out["IdentityProviderName"] = value["identity_provider_name"]
    import capo_amplifygen3.types.identity_provider_config_request

    out["IdentityProviderConfig"] = (
        capo_amplifygen3.types.identity_provider_config_request.serialize_json(
            value["identity_provider_config"]
        )
    )
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    return out


def deserialize_json(data: dict) -> PutIdentityProviderConfigRequest:
    out: PutIdentityProviderConfigRequest = {}  # type: ignore[typeddict-item]
    if data.get("AppName") is not None:
        out["app_name"] = data["AppName"]
    else:
        out["app_name"] = ""
    if data.get("IdentityProviderName") is not None:
        out["identity_provider_name"] = data["IdentityProviderName"]
    else:
        out["identity_provider_name"] = ""
    if data.get("IdentityProviderConfig") is not None:
        import capo_amplifygen3.types.identity_provider_config_request

        out["identity_provider_config"] = (
            capo_amplifygen3.types.identity_provider_config_request.deserialize_json(
                data["IdentityProviderConfig"]
            )
        )
    else:
        out["identity_provider_config"] = {"$unknown": {"name": ""}}
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    return out


def redact_sensitive(value: PutIdentityProviderConfigRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "identity_provider_config" in value:
        import capo_amplifygen3.types.identity_provider_config_request

        out["identity_provider_config"] = (
            capo_amplifygen3.types.identity_provider_config_request.redact_sensitive(
                value["identity_provider_config"]
            )
        )
    return out
