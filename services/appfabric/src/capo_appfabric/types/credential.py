"""Generated from Smithy shape ``com.amazonaws.appfabric#Credential``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_appfabric.errors import SerializationError
from capo_appfabric.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_appfabric.types.api_key_credential
    import capo_appfabric.types.oauth2_credential


class CredentialOauth2CredentialMember(TypedDict, closed=True):
    oauth2Credential: "capo_appfabric.types.oauth2_credential.Oauth2Credential"


class CredentialApiKeyCredentialMember(TypedDict, closed=True):
    apiKeyCredential: "capo_appfabric.types.api_key_credential.ApiKeyCredential"


Credential: TypeAlias = (
    CredentialOauth2CredentialMember
    | CredentialApiKeyCredentialMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: Credential) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"Credential: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "oauth2Credential" in value:
        import capo_appfabric.types.oauth2_credential

        return {
            "oauth2Credential": capo_appfabric.types.oauth2_credential._serialize_json(
                value["oauth2Credential"]
            )
        }
    elif "apiKeyCredential" in value:
        import capo_appfabric.types.api_key_credential

        return {
            "apiKeyCredential": capo_appfabric.types.api_key_credential._serialize_json(
                value["apiKeyCredential"]
            )
        }
    else:
        raise SerializationError("Credential: no variant present")


def _redact_sensitive(value: Credential) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "oauth2Credential" in value:
        import capo_appfabric.types.oauth2_credential

        out["oauth2Credential"] = (
            capo_appfabric.types.oauth2_credential._redact_sensitive(
                value["oauth2Credential"]
            )
        )
    if "apiKeyCredential" in value:
        import capo_appfabric.types.api_key_credential

        out["apiKeyCredential"] = (
            capo_appfabric.types.api_key_credential._redact_sensitive(
                value["apiKeyCredential"]
            )
        )
    return out
