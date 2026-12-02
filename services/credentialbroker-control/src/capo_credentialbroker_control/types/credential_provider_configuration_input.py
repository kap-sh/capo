"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#CredentialProviderConfigurationInput``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_credentialbroker_control.errors import (
    DeserializationError,
    SerializationError,
)
from capo_credentialbroker_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.api_key_credential_provider_configuration_input
    import capo_credentialbroker_control.types.o_auth_credential_provider_configuration_input


class CredentialProviderConfigurationInputOauthConfigurationMember(
    TypedDict, closed=True
):
    oauthConfiguration: "capo_credentialbroker_control.types.o_auth_credential_provider_configuration_input.OAuthCredentialProviderConfigurationInput"


class CredentialProviderConfigurationInputApiKeyConfigurationMember(
    TypedDict, closed=True
):
    apiKeyConfiguration: "capo_credentialbroker_control.types.api_key_credential_provider_configuration_input.ApiKeyCredentialProviderConfigurationInput"


CredentialProviderConfigurationInput: TypeAlias = (
    CredentialProviderConfigurationInputOauthConfigurationMember
    | CredentialProviderConfigurationInputApiKeyConfigurationMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def serialize_json(value: CredentialProviderConfigurationInput) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"CredentialProviderConfigurationInput: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "oauthConfiguration" in value:
        import capo_credentialbroker_control.types.o_auth_credential_provider_configuration_input

        return {
            "oauthConfiguration": capo_credentialbroker_control.types.o_auth_credential_provider_configuration_input.serialize_json(
                value["oauthConfiguration"]
            )
        }
    elif "apiKeyConfiguration" in value:
        import capo_credentialbroker_control.types.api_key_credential_provider_configuration_input

        return {
            "apiKeyConfiguration": capo_credentialbroker_control.types.api_key_credential_provider_configuration_input.serialize_json(
                value["apiKeyConfiguration"]
            )
        }
    else:
        raise SerializationError(
            "CredentialProviderConfigurationInput: no variant present"
        )


def deserialize_json(data: dict) -> CredentialProviderConfigurationInput:
    if data.get("oauthConfiguration") is not None:
        import capo_credentialbroker_control.types.o_auth_credential_provider_configuration_input

        return {
            "oauthConfiguration": capo_credentialbroker_control.types.o_auth_credential_provider_configuration_input.deserialize_json(
                data["oauthConfiguration"]
            )
        }
    elif data.get("apiKeyConfiguration") is not None:
        import capo_credentialbroker_control.types.api_key_credential_provider_configuration_input

        return {
            "apiKeyConfiguration": capo_credentialbroker_control.types.api_key_credential_provider_configuration_input.deserialize_json(
                data["apiKeyConfiguration"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "CredentialProviderConfigurationInput: no recognized variant key"
        )


def redact_sensitive(value: CredentialProviderConfigurationInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "oauthConfiguration" in value:
        import capo_credentialbroker_control.types.o_auth_credential_provider_configuration_input

        out["oauthConfiguration"] = (
            capo_credentialbroker_control.types.o_auth_credential_provider_configuration_input.redact_sensitive(
                value["oauthConfiguration"]
            )
        )
    if "apiKeyConfiguration" in value:
        import capo_credentialbroker_control.types.api_key_credential_provider_configuration_input

        out["apiKeyConfiguration"] = (
            capo_credentialbroker_control.types.api_key_credential_provider_configuration_input.redact_sensitive(
                value["apiKeyConfiguration"]
            )
        )
    return out
