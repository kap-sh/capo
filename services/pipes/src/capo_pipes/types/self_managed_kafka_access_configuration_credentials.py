"""Generated from Smithy shape ``com.amazonaws.pipes#SelfManagedKafkaAccessConfigurationCredentials``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_pipes.errors import DeserializationError, SerializationError
from capo_pipes.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_pipes.types.secret_manager_arn


class SelfManagedKafkaAccessConfigurationCredentialsBasicAuthMember(
    TypedDict, closed=True
):
    BasicAuth: "capo_pipes.types.secret_manager_arn.SecretManagerArn"


class SelfManagedKafkaAccessConfigurationCredentialsSaslScram512AuthMember(
    TypedDict, closed=True
):
    SaslScram512Auth: "capo_pipes.types.secret_manager_arn.SecretManagerArn"


class SelfManagedKafkaAccessConfigurationCredentialsSaslScram256AuthMember(
    TypedDict, closed=True
):
    SaslScram256Auth: "capo_pipes.types.secret_manager_arn.SecretManagerArn"


class SelfManagedKafkaAccessConfigurationCredentialsClientCertificateTlsAuthMember(
    TypedDict, closed=True
):
    ClientCertificateTlsAuth: "capo_pipes.types.secret_manager_arn.SecretManagerArn"


SelfManagedKafkaAccessConfigurationCredentials: TypeAlias = (
    SelfManagedKafkaAccessConfigurationCredentialsBasicAuthMember
    | SelfManagedKafkaAccessConfigurationCredentialsSaslScram512AuthMember
    | SelfManagedKafkaAccessConfigurationCredentialsSaslScram256AuthMember
    | SelfManagedKafkaAccessConfigurationCredentialsClientCertificateTlsAuthMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: SelfManagedKafkaAccessConfigurationCredentials) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"SelfManagedKafkaAccessConfigurationCredentials: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "BasicAuth" in value:
        return {"BasicAuth": value["BasicAuth"]}
    elif "SaslScram512Auth" in value:
        return {"SaslScram512Auth": value["SaslScram512Auth"]}
    elif "SaslScram256Auth" in value:
        return {"SaslScram256Auth": value["SaslScram256Auth"]}
    elif "ClientCertificateTlsAuth" in value:
        return {"ClientCertificateTlsAuth": value["ClientCertificateTlsAuth"]}
    else:
        raise SerializationError(
            "SelfManagedKafkaAccessConfigurationCredentials: no variant present"
        )


def _deserialize_json(data: dict) -> SelfManagedKafkaAccessConfigurationCredentials:
    if data.get("BasicAuth") is not None:
        return {"BasicAuth": data["BasicAuth"]}
    elif data.get("SaslScram512Auth") is not None:
        return {"SaslScram512Auth": data["SaslScram512Auth"]}
    elif data.get("SaslScram256Auth") is not None:
        return {"SaslScram256Auth": data["SaslScram256Auth"]}
    elif data.get("ClientCertificateTlsAuth") is not None:
        return {"ClientCertificateTlsAuth": data["ClientCertificateTlsAuth"]}
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "SelfManagedKafkaAccessConfigurationCredentials: no recognized variant key"
        )
