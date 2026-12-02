"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#CredentialProviderConfigurationOutput``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_credentialbroker_control.errors import (
    DeserializationError,
    SerializationError,
)
from capo_credentialbroker_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.api_key_credential_provider_configuration_output
    import capo_credentialbroker_control.types.o_auth_credential_provider_configuration_output


class CredentialProviderConfigurationOutputOauthConfigurationMember(
    TypedDict, closed=True
):
    oauthConfiguration: "capo_credentialbroker_control.types.o_auth_credential_provider_configuration_output.OAuthCredentialProviderConfigurationOutput"


class CredentialProviderConfigurationOutputApiKeyConfigurationMember(
    TypedDict, closed=True
):
    apiKeyConfiguration: "capo_credentialbroker_control.types.api_key_credential_provider_configuration_output.ApiKeyCredentialProviderConfigurationOutput"


CredentialProviderConfigurationOutput: TypeAlias = (
    CredentialProviderConfigurationOutputOauthConfigurationMember
    | CredentialProviderConfigurationOutputApiKeyConfigurationMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def serialize_json(value: CredentialProviderConfigurationOutput) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"CredentialProviderConfigurationOutput: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "oauthConfiguration" in value:
        import capo_credentialbroker_control.types.o_auth_credential_provider_configuration_output

        return {
            "oauthConfiguration": capo_credentialbroker_control.types.o_auth_credential_provider_configuration_output.serialize_json(
                value["oauthConfiguration"]
            )
        }
    elif "apiKeyConfiguration" in value:
        import capo_credentialbroker_control.types.api_key_credential_provider_configuration_output

        return {
            "apiKeyConfiguration": capo_credentialbroker_control.types.api_key_credential_provider_configuration_output.serialize_json(
                value["apiKeyConfiguration"]
            )
        }
    else:
        raise SerializationError(
            "CredentialProviderConfigurationOutput: no variant present"
        )


def deserialize_json(data: dict) -> CredentialProviderConfigurationOutput:
    if data.get("oauthConfiguration") is not None:
        import capo_credentialbroker_control.types.o_auth_credential_provider_configuration_output

        return {
            "oauthConfiguration": capo_credentialbroker_control.types.o_auth_credential_provider_configuration_output.deserialize_json(
                data["oauthConfiguration"]
            )
        }
    elif data.get("apiKeyConfiguration") is not None:
        import capo_credentialbroker_control.types.api_key_credential_provider_configuration_output

        return {
            "apiKeyConfiguration": capo_credentialbroker_control.types.api_key_credential_provider_configuration_output.deserialize_json(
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
            "CredentialProviderConfigurationOutput: no recognized variant key"
        )
