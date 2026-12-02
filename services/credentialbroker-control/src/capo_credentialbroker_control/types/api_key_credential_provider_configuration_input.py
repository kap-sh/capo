"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#ApiKeyCredentialProviderConfigurationInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.api_key_secret_input


class ApiKeyCredentialProviderConfigurationInput(TypedDict, closed=True):
    api_key_secret_input: NotRequired[
        "capo_credentialbroker_control.types.api_key_secret_input.ApiKeySecretInput"
    ]
    """<p>API key material: a raw managed key or an external secret reference.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ApiKeyCredentialProviderConfigurationInput) -> dict:
    out: dict = {}
    if "api_key_secret_input" in value:
        import capo_credentialbroker_control.types.api_key_secret_input

        out["apiKeySecretInput"] = (
            capo_credentialbroker_control.types.api_key_secret_input.serialize_json(
                value["api_key_secret_input"]
            )
        )
    return out


def deserialize_json(data: dict) -> ApiKeyCredentialProviderConfigurationInput:
    out: ApiKeyCredentialProviderConfigurationInput = {}  # type: ignore[typeddict-item]
    if data.get("apiKeySecretInput") is not None:
        import capo_credentialbroker_control.types.api_key_secret_input

        out["api_key_secret_input"] = (
            capo_credentialbroker_control.types.api_key_secret_input.deserialize_json(
                data["apiKeySecretInput"]
            )
        )
    return out


def redact_sensitive(
    value: ApiKeyCredentialProviderConfigurationInput,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "api_key_secret_input" in value:
        import capo_credentialbroker_control.types.api_key_secret_input

        out["api_key_secret_input"] = (
            capo_credentialbroker_control.types.api_key_secret_input.redact_sensitive(
                value["api_key_secret_input"]
            )
        )
    return out
