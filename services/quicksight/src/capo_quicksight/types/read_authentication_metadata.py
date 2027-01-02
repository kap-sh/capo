"""Generated from Smithy shape ``com.amazonaws.quicksight#ReadAuthenticationMetadata``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_quicksight.errors import DeserializationError
from capo_quicksight.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_quicksight.types.read_api_key_connection_metadata
    import capo_quicksight.types.read_authorization_code_grant_metadata
    import capo_quicksight.types.read_basic_auth_connection_metadata
    import capo_quicksight.types.read_client_credentials_grant_metadata
    import capo_quicksight.types.read_iam_connection_metadata
    import capo_quicksight.types.read_none_connection_metadata


class ReadAuthenticationMetadataAuthorizationCodeGrantMetadataMember(
    TypedDict, closed=True
):
    AuthorizationCodeGrantMetadata: "capo_quicksight.types.read_authorization_code_grant_metadata.ReadAuthorizationCodeGrantMetadata"


class ReadAuthenticationMetadataClientCredentialsGrantMetadataMember(
    TypedDict, closed=True
):
    ClientCredentialsGrantMetadata: "capo_quicksight.types.read_client_credentials_grant_metadata.ReadClientCredentialsGrantMetadata"


class ReadAuthenticationMetadataBasicAuthConnectionMetadataMember(
    TypedDict, closed=True
):
    BasicAuthConnectionMetadata: "capo_quicksight.types.read_basic_auth_connection_metadata.ReadBasicAuthConnectionMetadata"


class ReadAuthenticationMetadataApiKeyConnectionMetadataMember(TypedDict, closed=True):
    ApiKeyConnectionMetadata: "capo_quicksight.types.read_api_key_connection_metadata.ReadAPIKeyConnectionMetadata"


class ReadAuthenticationMetadataNoneConnectionMetadataMember(TypedDict, closed=True):
    NoneConnectionMetadata: (
        "capo_quicksight.types.read_none_connection_metadata.ReadNoneConnectionMetadata"
    )


class ReadAuthenticationMetadataIamConnectionMetadataMember(TypedDict, closed=True):
    IamConnectionMetadata: (
        "capo_quicksight.types.read_iam_connection_metadata.ReadIamConnectionMetadata"
    )


ReadAuthenticationMetadata: TypeAlias = (
    ReadAuthenticationMetadataAuthorizationCodeGrantMetadataMember
    | ReadAuthenticationMetadataClientCredentialsGrantMetadataMember
    | ReadAuthenticationMetadataBasicAuthConnectionMetadataMember
    | ReadAuthenticationMetadataApiKeyConnectionMetadataMember
    | ReadAuthenticationMetadataNoneConnectionMetadataMember
    | ReadAuthenticationMetadataIamConnectionMetadataMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ReadAuthenticationMetadata:
    if data.get("AuthorizationCodeGrantMetadata") is not None:
        import capo_quicksight.types.read_authorization_code_grant_metadata

        return {
            "AuthorizationCodeGrantMetadata": capo_quicksight.types.read_authorization_code_grant_metadata._deserialize_json(
                data["AuthorizationCodeGrantMetadata"]
            )
        }
    elif data.get("ClientCredentialsGrantMetadata") is not None:
        import capo_quicksight.types.read_client_credentials_grant_metadata

        return {
            "ClientCredentialsGrantMetadata": capo_quicksight.types.read_client_credentials_grant_metadata._deserialize_json(
                data["ClientCredentialsGrantMetadata"]
            )
        }
    elif data.get("BasicAuthConnectionMetadata") is not None:
        import capo_quicksight.types.read_basic_auth_connection_metadata

        return {
            "BasicAuthConnectionMetadata": capo_quicksight.types.read_basic_auth_connection_metadata._deserialize_json(
                data["BasicAuthConnectionMetadata"]
            )
        }
    elif data.get("ApiKeyConnectionMetadata") is not None:
        import capo_quicksight.types.read_api_key_connection_metadata

        return {
            "ApiKeyConnectionMetadata": capo_quicksight.types.read_api_key_connection_metadata._deserialize_json(
                data["ApiKeyConnectionMetadata"]
            )
        }
    elif data.get("NoneConnectionMetadata") is not None:
        import capo_quicksight.types.read_none_connection_metadata

        return {
            "NoneConnectionMetadata": capo_quicksight.types.read_none_connection_metadata._deserialize_json(
                data["NoneConnectionMetadata"]
            )
        }
    elif data.get("IamConnectionMetadata") is not None:
        import capo_quicksight.types.read_iam_connection_metadata

        return {
            "IamConnectionMetadata": capo_quicksight.types.read_iam_connection_metadata._deserialize_json(
                data["IamConnectionMetadata"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "ReadAuthenticationMetadata: no recognized variant key"
        )


def _redact_sensitive(value: ReadAuthenticationMetadata) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "BasicAuthConnectionMetadata" in value:
        import capo_quicksight.types.read_basic_auth_connection_metadata

        out["BasicAuthConnectionMetadata"] = (
            capo_quicksight.types.read_basic_auth_connection_metadata._redact_sensitive(
                value["BasicAuthConnectionMetadata"]
            )
        )
    if "ApiKeyConnectionMetadata" in value:
        import capo_quicksight.types.read_api_key_connection_metadata

        out["ApiKeyConnectionMetadata"] = (
            capo_quicksight.types.read_api_key_connection_metadata._redact_sensitive(
                value["ApiKeyConnectionMetadata"]
            )
        )
    return out
