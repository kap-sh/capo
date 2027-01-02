"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#IntegrationCredential``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_cloudwatchomni.errors import SerializationError
from capo_cloudwatchomni.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.api_key_credential
    import capo_cloudwatchomni.types.o_auth_client_credential
    import capo_cloudwatchomni.types.o_auth_code_credential


class IntegrationCredentialOauthCodeCredentialMember(TypedDict, closed=True):
    oauthCodeCredential: (
        "capo_cloudwatchomni.types.o_auth_code_credential.OAuthCodeCredential"
    )


class IntegrationCredentialOauthClientCredentialMember(TypedDict, closed=True):
    oauthClientCredential: (
        "capo_cloudwatchomni.types.o_auth_client_credential.OAuthClientCredential"
    )


class IntegrationCredentialApiKeyCredentialMember(TypedDict, closed=True):
    apiKeyCredential: "capo_cloudwatchomni.types.api_key_credential.ApiKeyCredential"


IntegrationCredential: TypeAlias = (
    IntegrationCredentialOauthCodeCredentialMember
    | IntegrationCredentialOauthClientCredentialMember
    | IntegrationCredentialApiKeyCredentialMember
    | UnknownUnionMember
)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: IntegrationCredential) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"IntegrationCredential: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "oauthCodeCredential" in value:
        import capo_cloudwatchomni.types.o_auth_code_credential

        return {
            "oauthCodeCredential": capo_cloudwatchomni.types.o_auth_code_credential._serialize_cbor(
                value["oauthCodeCredential"]
            )
        }
    elif "oauthClientCredential" in value:
        import capo_cloudwatchomni.types.o_auth_client_credential

        return {
            "oauthClientCredential": capo_cloudwatchomni.types.o_auth_client_credential._serialize_cbor(
                value["oauthClientCredential"]
            )
        }
    elif "apiKeyCredential" in value:
        import capo_cloudwatchomni.types.api_key_credential

        return {
            "apiKeyCredential": capo_cloudwatchomni.types.api_key_credential._serialize_cbor(
                value["apiKeyCredential"]
            )
        }
    else:
        raise SerializationError("IntegrationCredential: no variant present")


def _redact_sensitive(value: IntegrationCredential) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "oauthCodeCredential" in value:
        out["oauthCodeCredential"] = "*** Sensitive Data Redacted ***"
    if "oauthClientCredential" in value:
        out["oauthClientCredential"] = "*** Sensitive Data Redacted ***"
    if "apiKeyCredential" in value:
        out["apiKeyCredential"] = "*** Sensitive Data Redacted ***"
    return out
